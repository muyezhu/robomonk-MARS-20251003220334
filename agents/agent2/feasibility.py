"""Utilities for assessing experiment feasibility using external tooling."""
from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional

import requests


LOGGER = logging.getLogger(__name__)


@dataclass
class SearchResult:
    """A lightweight container for Google search results."""

    title: str
    link: str
    snippet: str


@dataclass
class QueryBundle:
    """Collects the raw query and the results returned by the search API."""

    query: str
    results: List[SearchResult] = field(default_factory=list)


class GoogleSearchTool:
    """Simple wrapper around the Google Custom Search API.

    The class is intentionally lightweight so it can be easily swapped with a
    different implementation or mocked in tests.  It only performs real network
    requests when both ``GOOGLE_SEARCH_API_KEY`` and ``GOOGLE_SEARCH_CX`` are
    configured in the environment.  Otherwise, it returns empty results to keep
    the agent deterministic during local development and tests.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        search_engine_id: Optional[str] = None,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.api_key = api_key or os.getenv("GOOGLE_SEARCH_API_KEY")
        self.search_engine_id = search_engine_id or os.getenv("GOOGLE_SEARCH_CX")
        self._session = session or requests.Session()

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key and self.search_engine_id)

    def search(self, query: str, *, num_results: int = 3) -> List[SearchResult]:
        if not query.strip():
            return []

        if not self.is_configured:
            LOGGER.debug("GoogleSearchTool not configured. Returning empty results for query '%s'.", query)
            return []

        params = {
            "key": self.api_key,
            "cx": self.search_engine_id,
            "q": query,
            "num": num_results,
        }
        try:
            response = self._session.get(
                "https://www.googleapis.com/customsearch/v1",
                params=params,
                timeout=10,
            )
            response.raise_for_status()
            payload = response.json()
        except Exception as exc:  # pragma: no cover - best effort logging
            LOGGER.warning("Google Search API call failed for query '%s': %s", query, exc)
            return []

        items = payload.get("items", []) if isinstance(payload, dict) else []
        results: List[SearchResult] = []
        for item in items[:num_results]:
            results.append(
                SearchResult(
                    title=item.get("title", ""),
                    link=item.get("link", ""),
                    snippet=item.get("snippet", ""),
                )
            )
        return results


class FeasibilityAnalyzer:
    """Coordinates tool usage and synthesises feasibility conclusions."""

    def __init__(
        self,
        search_tool: Optional[GoogleSearchTool] = None,
        agent3_callback: Optional[Callable[[List[Dict[str, Any]]], Dict[str, Any]]] = None,
    ) -> None:
        self.search_tool = search_tool or GoogleSearchTool()
        self.agent3_callback = agent3_callback or self._default_agent3_callback

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------
    def analyze_protocol(self, protocol: "Protocol") -> Dict[str, Any]:
        """Run scoping logic and produce a feasibility assessment."""

        step_assessments: List[Dict[str, Any]] = []
        for step in protocol.validation_steps:
            scoped_topic = self._normalise_topic(step.get("description", ""))
            queries = self._build_queries(scoped_topic)
            search_results = self._execute_queries(queries)
            step_assessments.append(
                {
                    "step_id": step.get("step_id"),
                    "topic": scoped_topic,
                    "queries": search_results,
                }
            )

        requirement_overview = self._summarise_requirements(step_assessments)
        agent3_feedback = self.agent3_callback(requirement_overview)
        feasibility_summary = self._synthesise_findings(step_assessments, agent3_feedback)

        return feasibility_summary

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------
    def _normalise_topic(self, description: str) -> str:
        description = description or ""
        lowered = description.lower()
        if lowered.startswith("test premise:"):
            return description.split(":", 1)[1].strip()
        return description.strip() or "General validation"

    def _build_queries(self, topic: str) -> Dict[str, List[str]]:
        base_topic = topic or "the experiment"
        return {
            "data": [f"Public datasets for {base_topic}"],
            "tools": [f"Lab equipment for {base_topic}"],
            "software": [
                f"Python libraries for {base_topic} analysis",
                f"Availability of computational model for {base_topic}",
            ],
        }

    def _execute_queries(self, queries: Dict[str, Iterable[str]]) -> Dict[str, List[QueryBundle]]:
        grouped_results: Dict[str, List[QueryBundle]] = {}
        for category, category_queries in queries.items():
            grouped_results[category] = []
            for query in category_queries:
                results = self.search_tool.search(query)
                grouped_results[category].append(QueryBundle(query=query, results=results))
        return grouped_results

    def _summarise_requirements(self, step_assessments: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        overview: List[Dict[str, Any]] = []
        for assessment in step_assessments:
            has_data = any(bundle.results for bundle in assessment["queries"]["data"])
            has_tools = any(bundle.results for bundle in assessment["queries"]["tools"])
            has_software = any(bundle.results for bundle in assessment["queries"]["software"])
            overview.append(
                {
                    "step_id": assessment["step_id"],
                    "topic": assessment["topic"],
                    "has_data": has_data,
                    "has_tools": has_tools,
                    "has_software": has_software,
                }
            )
        return overview

    def _synthesise_findings(
        self,
        step_assessments: List[Dict[str, Any]],
        agent3_feedback: Dict[str, Any],
    ) -> Dict[str, Any]:
        total_steps = len(step_assessments)
        data_hits = sum(1 for step in step_assessments if any(bundle.results for bundle in step["queries"]["data"]))
        tool_hits = sum(1 for step in step_assessments if any(bundle.results for bundle in step["queries"]["tools"]))
        software_open_source_hits = self._count_open_source_hits(step_assessments)
        software_total_hits = sum(
            1 for step in step_assessments for bundle in step["queries"]["software"] if bundle.results
        )

        data_obtainability = self._categorise_data_availability(data_hits, total_steps)
        tools_availability = self._categorise_tooling_availability(tool_hits, software_open_source_hits, software_total_hits)

        search_confidence = 0.0
        if total_steps:
            available_categories = 0
            for step in step_assessments:
                if any(bundle.results for bundle in step["queries"]["data"]):
                    available_categories += 1
                if any(bundle.results for bundle in step["queries"]["tools"]):
                    available_categories += 1
                if any(bundle.results for bundle in step["queries"]["software"]):
                    available_categories += 1
            search_confidence = available_categories / (3 * total_steps)

        agent3_confidence = float(agent3_feedback.get("confidence", 0.0)) if agent3_feedback else 0.0
        combined_confidence = min(1.0, (search_confidence + agent3_confidence) / 2)

        summary_parts = [
            f"Assessed {total_steps} validation step{'s' if total_steps != 1 else ''}.",
            f"Data obtainability is {data_obtainability.replace('_', ' ').lower()}.",
            f"Tools availability is {tools_availability.replace('_', ' ').lower()}.",
        ]
        if agent3_feedback:
            feasibility_word = "positive" if agent3_feedback.get("feasible") else "constrained"
            summary_parts.append(
                f"Agent 3 returned a {feasibility_word} outlook (confidence {agent3_confidence:.2f})."
            )

        return {
            "data_obtainability": data_obtainability,
            "tools_availability": tools_availability,
            "confidence_score": round(combined_confidence, 2),
            "summary": " ".join(summary_parts),
            "agent3_feedback": agent3_feedback,
            "step_scopes": [
                {
                    "step_id": step["step_id"],
                    "topic": step["topic"],
                    "queries": {
                        category: [
                            {
                                "query": bundle.query,
                                "results": [result.__dict__ for result in bundle.results],
                            }
                            for bundle in step["queries"][category]
                        ]
                        for category in step["queries"]
                    },
                }
                for step in step_assessments
            ],
        }

    def _categorise_data_availability(self, hits: int, total_steps: int) -> str:
        if hits <= 0:
            return "UNAVAILABLE"
        if total_steps and hits == total_steps:
            return "PUBLIC"
        return "PRIVATE"

    def _categorise_tooling_availability(
        self,
        lab_hits: int,
        open_source_hits: int,
        software_hits: int,
    ) -> str:
        if open_source_hits > 0:
            return "OPEN_SOURCE"
        if lab_hits > 0 or software_hits > 0:
            return "COMMERCIAL"
        return "REQUIRES_DEVELOPMENT"

    def _count_open_source_hits(self, step_assessments: List[Dict[str, Any]]) -> int:
        open_source_domains = ("github.com", "gitlab.com", "pypi.org", "readthedocs", "docs.scipy.org")
        hits = 0
        for step in step_assessments:
            for bundle in step["queries"]["software"]:
                for result in bundle.results:
                    link = result.link.lower()
                    if any(domain in link for domain in open_source_domains):
                        hits += 1
        return hits

    def _default_agent3_callback(self, requirements: List[Dict[str, Any]]) -> Dict[str, Any]:
        if not requirements:
            return {
                "feasible": True,
                "confidence": 0.6,
                "details": "No validation steps supplied; assuming baseline feasibility.",
            }

        fulfilled = sum(
            1
            for requirement in requirements
            if requirement["has_data"] or requirement["has_tools"] or requirement["has_software"]
        )
        feasibility_ratio = fulfilled / len(requirements)
        feasible = feasibility_ratio >= 0.4
        confidence = 0.6 + 0.3 * feasibility_ratio
        return {
            "feasible": feasible,
            "confidence": round(confidence, 2),
            "details": "Mocked Agent 3 assessment based on resource coverage.",
        }


__all__ = ["GoogleSearchTool", "FeasibilityAnalyzer", "QueryBundle", "SearchResult"]

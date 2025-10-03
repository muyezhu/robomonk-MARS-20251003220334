"""Agent 2: Experiment Designer implementation using Google ADK primitives."""

from __future__ import annotations

import logging
import re
import uuid
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, validator

logger = logging.getLogger(__name__)


@dataclass
class GoogleADKConfig:
    """Lightweight configuration placeholder for Google ADK integration."""

    agent_display_name: str = "Agent 2: Experiment Designer"
    version: str = "v0"


class GoogleADKAgent:
    """Minimal stub representing a Google ADK powered agent."""

    def __init__(self, config: GoogleADKConfig | None = None) -> None:
        self.config = config or GoogleADKConfig()
        logger.debug("Initialized Google ADK agent with config: %s", self.config)

    def build_protocol(self, hypothesis: "HypothesisPayload") -> "Protocol":
        """Construct a protocol for the incoming hypothesis payload."""
        premises = extract_key_premises(hypothesis.statement, hypothesis.core_assumptions)
        if not premises:
            raise ValueError("Unable to derive premises from the supplied hypothesis.")

        validation_steps = scaffold_validation_steps(premises)
        requirements_list = derive_requirements_from_steps(validation_steps)
        feasibility_summary = {
            "status": "pending-confirmation",
            "requirements": requirements_list,
        }

        protocol = Protocol(
            protocol_id=str(uuid.uuid4()),
            linked_hypothesis_id=hypothesis.hypothesis_id,
            validation_steps=validation_steps,
            feasibility_assessment=feasibility_summary,
        )

        protocol_json = protocol.dict()
        confirm_protocol_with_hypothesizer(protocol_json)
        check_build_feasibility(requirements_list)

        return protocol


class HypothesisPayload(BaseModel):
    """Schema describing the hypothesis received from Agent 1."""

    hypothesis_id: str = Field(..., description="Unique identifier from Agent 1")
    statement: str = Field(..., description="Primary hypothesis statement")
    core_assumptions: List[str] = Field(
        default_factory=list, description="Foundational assumptions for the hypothesis"
    )

    @validator("statement")
    def validate_statement(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Hypothesis statement cannot be empty.")
        return value


class ValidationStep(BaseModel):
    step_id: str
    premise: str
    objective: str
    required_capabilities: List[str]
    success_criteria: str


class Protocol(BaseModel):
    protocol_id: str
    linked_hypothesis_id: str
    validation_steps: List[ValidationStep]
    feasibility_assessment: Dict[str, Any]


def extract_key_premises(statement: str, assumptions: Iterable[str]) -> List[str]:
    """Derive a list of key premises from the hypothesis statement and assumptions."""

    statement_segments = [
        segment.strip()
        for segment in re.split(r"(?<=[.!?])\s+|;|\n", statement)
        if segment.strip()
    ]
    assumption_segments = [assumption.strip() for assumption in assumptions if assumption.strip()]

    premises: List[str] = []
    for segment in statement_segments + assumption_segments:
        if segment and segment not in premises:
            premises.append(segment)

    logger.debug("Extracted premises: %s", premises)
    return premises


def scaffold_validation_steps(premises: Iterable[str]) -> List[ValidationStep]:
    """Create a scaffold of validation steps corresponding to each premise."""

    steps: List[ValidationStep] = []
    for index, premise in enumerate(premises, start=1):
        step_id = f"step-{index}"
        objective = f"Validate the premise: '{premise}'"
        required_capabilities = infer_required_capabilities(premise)
        success_criteria = " ".join(
            [
                "Evidence collected that directly supports or refutes the premise,",
                "with documented methodology.",
            ]
        )
        steps.append(
            ValidationStep(
                step_id=step_id,
                premise=premise,
                objective=objective,
                required_capabilities=required_capabilities,
                success_criteria=success_criteria,
            )
        )
        logger.debug("Scaffolded validation step %s for premise '%s'", step_id, premise)

    return steps


def infer_required_capabilities(premise: str) -> List[str]:
    """Heuristic mapping from premise content to required capabilities."""

    capabilities: List[str] = []
    normalized = premise.lower()
    if any(keyword in normalized for keyword in ("model", "simulate", "simulation")):
        capabilities.append("simulation-environment")
    if any(keyword in normalized for keyword in ("collect", "dataset", "data")):
        capabilities.append("data-collection")
    if any(keyword in normalized for keyword in ("analy", "statistical", "metrics")):
        capabilities.append("analysis-toolkit")
    if not capabilities:
        capabilities.append("domain-expert-review")

    logger.debug("Inferred capabilities %s for premise '%s'", capabilities, premise)
    return capabilities


def derive_requirements_from_steps(steps: Iterable[ValidationStep]) -> List[Dict[str, Any]]:
    """Aggregate requirements extracted from the validation steps."""

    requirements: List[Dict[str, Any]] = []
    for step in steps:
        requirements.append(
            {
                "step_id": step.step_id,
                "premise": step.premise,
                "required_capabilities": step.required_capabilities,
            }
        )
    logger.debug("Derived requirements: %s", requirements)
    return requirements


def confirm_protocol_with_hypothesizer(protocol_json: Dict[str, Any]) -> None:
    """Placeholder for communicating the drafted protocol back to Agent 1."""

    logger.info("Sending protocol to Agent 1 for confirmation: %s", protocol_json)


def check_build_feasibility(requirements_list: List[Dict[str, Any]]) -> None:
    """Placeholder for dispatching feasibility checks to Agent 3."""

    logger.info("Requesting feasibility assessment from Agent 3: %s", requirements_list)


adk_agent = GoogleADKAgent()
app = FastAPI(title="Agent 2: Experiment Designer", version="0.1.0")


@app.post("/design-protocol", response_model=Protocol)
def design_protocol_endpoint(hypothesis: HypothesisPayload) -> Protocol:
    """Primary API endpoint that accepts a hypothesis and returns a protocol."""

    try:
        protocol = adk_agent.build_protocol(hypothesis)
    except ValueError as error:
        logger.error("Failed to build protocol: %s", error)
        raise HTTPException(status_code=400, detail=str(error)) from error

    return protocol

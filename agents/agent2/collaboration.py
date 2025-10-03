"""Agent collaboration utilities for Agent 2."""
from __future__ import annotations

from typing import Optional

from .feasibility import FeasibilityAnalyzer, GoogleSearchTool
from .models import Protocol


def confirm_protocol_with_hypothesizer(protocol_json: Protocol) -> bool:
    """Simulates confirming the generated protocol with Agent 1 (Hypothesizer)."""

    print(f"CONFIRMING PROTOCOL WITH HYPOTHESIZER (Agent 1): {protocol_json.protocol_id}")
    return True


def check_build_feasibility(
    protocol: Protocol,
    *,
    search_tool: Optional[GoogleSearchTool] = None,
) -> dict:
    """Assess feasibility by combining tool outputs and Agent 3 feedback."""

    analyzer = FeasibilityAnalyzer(search_tool=search_tool)
    return analyzer.analyze_protocol(protocol)

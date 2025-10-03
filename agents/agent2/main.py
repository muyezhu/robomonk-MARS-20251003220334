import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uuid
from typing import List, Dict, Any

# Pydantic Models for Data Validation
class Hypothesis(BaseModel):
    hypothesis_id: str
    statement: str
    core_assumptions: List[str]

class ValidationStep(BaseModel):
    step_id: int
    premise: str
    action: str = "Awaiting definition"
    required_data: str = "Awaiting definition"
    required_tools: str = "Awaiting definition"
    success_criteria: str = "Awaiting definition"

class ExperimentProtocol(BaseModel):
    protocol_id: str
    linked_hypothesis_id: str
    validation_steps: List[ValidationStep]
    feasibility_assessment: Dict[str, Any] = Field(default_factory=dict)

# Placeholder functions for collaboration
def confirm_protocol_with_hypothesizer(protocol_json: dict):
    """Placeholder to send the protocol back to Agent 1 for confirmation."""
    print(f"Communicating with Agent 1: Confirming protocol {protocol_json['protocol_id']}")
    # In a real scenario, this would be an API call to Agent 1
    return {"status": "Protocol sent to Agent 1 for confirmation"}

def check_build_feasibility(requirements_list: list):
    """Placeholder to check data/tool feasibility with Agent 3."""
    print(f"Communicating with Agent 3: Checking feasibility of {requirements_list}")
    # In a real scenario, this would be an API call to Agent 3
    return {"status": "Feasibility check initiated with Agent 3"}

# FastAPI Application
app = FastAPI()

@app.post("/design-experiment/", response_model=ExperimentProtocol)
async def design_experiment(hypothesis: Hypothesis):
    """
    Accepts a hypothesis and decomposes it into a draft experiment protocol.
    """
    # 1. Decomposition Logic
    key_premises = [hypothesis.statement] + hypothesis.core_assumptions

    # 2. Protocol Scaffolding
    validation_steps = []
    for i, premise in enumerate(key_premises):
        step = ValidationStep(step_id=i + 1, premise=premise)
        validation_steps.append(step)

    protocol = ExperimentProtocol(
        protocol_id=f"protocol_{uuid.uuid4()}",
        linked_hypothesis_id=hypothesis.hypothesis_id,
        validation_steps=validation_steps
    )

    # 3. Collaboration Interfaces (calling placeholders)
    # Extract requirements for Agent 3
    all_requirements = [f"{step.required_data}, {step.required_tools}" for step in protocol.validation_steps]
    feasibility_status = check_build_feasibility(all_requirements)
    protocol.feasibility_assessment = feasibility_status

    # Send drafted protocol to Agent 1 for confirmation
    confirm_protocol_with_hypothesizer(protocol.model_dump())

    return protocol

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
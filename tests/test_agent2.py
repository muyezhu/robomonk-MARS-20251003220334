import pytest
from fastapi.testclient import TestClient
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.agent2.main import app

client = TestClient(app)

def test_design_experiment_endpoint_success():
    """
    Tests the successful creation of an experiment protocol via the API.
    """
    # Sample hypothesis data from Agent 1
    hypothesis_payload = {
        "hypothesis_id": "hyp_001",
        "statement": "Increased ad spend on social media boosts quarterly sales.",
        "core_assumptions": [
            "The target audience is active on social media.",
            "The ad creative is compelling.",
            "The sales attribution model is accurate."
        ]
    }

    response = client.post("/design-experiment/", json=hypothesis_payload)

    # Assertions
    assert response.status_code == 200
    protocol = response.json()
    assert "protocol_id" in protocol
    assert protocol["linked_hypothesis_id"] == "hyp_001"
    assert len(protocol["validation_steps"]) == 4  # 1 statement + 3 assumptions

    # Check that the premises are correctly listed
    premises = [step['premise'] for step in protocol['validation_steps']]
    assert hypothesis_payload['statement'] in premises
    for assumption in hypothesis_payload['core_assumptions']:
        assert assumption in premises

def test_design_experiment_input_validation():
    """
    Tests the API's response to invalid input.
    FastAPI and Pydantic should automatically return a 422 error.
    """
    invalid_payload = {
        "hypothesis_id": "hyp_002",
        # Missing 'statement' and 'core_assumptions'
    }

    response = client.post("/design-experiment/", json=invalid_payload)
    assert response.status_code == 422  # Unprocessable Entity
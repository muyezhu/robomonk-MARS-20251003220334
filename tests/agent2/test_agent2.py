import pytest
from fastapi.testclient import TestClient

from agents.agent2.main import app

client = TestClient(app)

def test_design_experiment_extra_success():
    """
    Tests the successful creation of an experiment protocol via the API.
    """
    # Sample hypothesis data from Agent 1
    hypothesis_payload = {
        "hypothesis_id": "hyp_001",
        "statement": "Increased ad spend on social media boosts quarterly sales.",
        "key_variables": {
            "independent": ["Social media advertising spend", "Ad creative quality"],
            "dependent": ["Annual revenue", "Quarterly sales"],
        },
        "core_assumptions": [
            "The target audience is active on social media.",
            "The ad creative is compelling.",
            "The sales attribution model is accurate."
        ],
        "status": "unverified"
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

def test_design_experiment_minimal_success():
    """
    Tests the successful creation of an experiment protocol with minimal valid input.
    """
    # Minimal valid hypothesis data
    hypothesis_payload = {
        "hypothesis_id": "hyp_002",
        "statement": "A new feature will increase user satisfaction.",
        "core_assumptions": ["Users find the feature useful"]
    }

    response = client.post("/design-experiment/", json=hypothesis_payload)

    # Assertions
    assert response.status_code == 200
    protocol = response.json()
    assert "protocol_id" in protocol
    assert protocol["linked_hypothesis_id"] == "hyp_002"
    assert len(protocol["validation_steps"]) == 2  # 1 statement + 1 assumption

    # Check that the premises are correctly listed
    premises = [step['premise'] for step in protocol['validation_steps']]
    assert hypothesis_payload['statement'] in premises
    for assumption in hypothesis_payload['core_assumptions']:
        assert assumption in premises

def test_design_experiment_missing_fields():
    """
    Tests the API's response to invalid input.
    FastAPI and Pydantic should automatically return a 422 error.
    """
    invalid_payload = {
        "hypothesis_id": "hyp_003",
    }

    response = client.post("/design-experiment/", json=invalid_payload)
    assert response.status_code == 422

def test_design_experiment_empty_assumptions():
    """
    Tests the API's handling of a hypothesis with empty core assumptions.
    """
    hypothesis_payload = {
        "hypothesis_id": "hyp_004",
        "statement": "Higher customer satisfaction leads to increased loyalty",
        "core_assumptions": []
    }

    response = client.post("/design-experiment/", json=hypothesis_payload)
    assert response.status_code == 422

def test_design_experiment_empty_statement():
    """
    Tests the API's handling of a hypothesis with an empty statement.
    """
    hypothesis_payload = {
        "hypothesis_id": "hyp_005",
        "statement": "",
        "core_assumptions": ["Assumption 1"]
    }

    response = client.post("/design-experiment/", json=hypothesis_payload)
    assert response.status_code == 422

def test_design_experiment_empty_hypothesis_id():
    """
    Tests the API's handling of a hypothesis with an empty hypothesis_id.
    """
    hypothesis_payload = {
        "hypothesis_id": "",
        "statement": "Some valid statement",
        "core_assumptions": ["Assumption 1"]
    }

    response = client.post("/design-experiment/", json=hypothesis_payload)
    assert response.status_code == 422

def test_design_experiment_wrong_types():
    """
    Tests the API's handling of a hypothesis with incorrect data types.
    """
    hypothesis_payload = {
        "hypothesis_id": 123,
        "statement": ["This should be a string"],
        "core_assumptions": "This should be a list"
    }

    response = client.post("/design-experiment/", json=hypothesis_payload)
    assert response.status_code == 422

def test_design_experiment_empty_payload():
    """
    Tests the API's handling of an empty payload.
    """
    response = client.post("/design-experiment/", json={})
    assert response.status_code == 422

def test_design_experiment_whitespace_inputs():
    """
    Tests the API's handling of inputs that are only whitespace.
    """
    hypothesis_payload = {
        "hypothesis_id": "   ",
        "statement": "   ",
        "core_assumptions": ["   "]
    }

    response = client.post("/design-experiment/", json=hypothesis_payload)
    assert response.status_code == 422
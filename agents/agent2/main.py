from fastapi import FastAPI, HTTPException

from .models import Hypothesis, Protocol
from .experiment_designer import decompose_hypothesis, generate_protocol
from .collaboration import confirm_protocol_with_hypothesizer, check_build_feasibility

app = FastAPI()


@app.post("/design_experiment/", response_model=Protocol)
async def design_experiment_endpoint(hypothesis: Hypothesis):
    """Design an experiment and evaluate its feasibility."""

    print(f"Received hypothesis: {hypothesis.hypothesis_id}")

    try:
        key_premises = decompose_hypothesis(hypothesis)
        if not key_premises:
            raise HTTPException(status_code=400, detail="Could not extract key premises from hypothesis.")
        print(f"Key premises: {key_premises}")

        protocol = generate_protocol(hypothesis.hypothesis_id, key_premises)
        print(f"Generated protocol: {protocol.protocol_id}")

        confirmation_status = confirm_protocol_with_hypothesizer(protocol)
        if not confirmation_status:
            raise HTTPException(status_code=503, detail="Protocol confirmation failed with Agent 1.")
        print(f"Protocol confirmed with Agent 1: {confirmation_status}")

        feasibility = check_build_feasibility(protocol)
        protocol.feasibility_assessment = feasibility
        print(f"Feasibility assessment: {feasibility}")

        return protocol

    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

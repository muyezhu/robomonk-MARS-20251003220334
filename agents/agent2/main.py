"""
Agent 2: Experiment Designer
Main FastAPI application that accepts hypotheses from Agent 1 and designs experiments
"""
import logging
from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any
import uvicorn
import json
from datetime import datetime

from .hypothesis_decomposer import HypothesisDecomposer
from .protocol_generator import ProtocolGenerator
from .collaboration_manager import CollaborationManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Agent 2: Experiment Designer",
    description="Designs experiments based on hypotheses from Agent 1",
    version="1.0.0"
)

# Initialize components
decomposer = HypothesisDecomposer()
protocol_gen = ProtocolGenerator()
collab_manager = CollaborationManager()


# Pydantic models for request/response
class HypothesisInput(BaseModel):
    """Input model for hypothesis from Agent 1"""
    hypothesis_id: str = Field(..., description="Unique identifier for the hypothesis")
    statement: str = Field(..., description="Full hypothesis statement")
    key_variables: Dict[str, List[str]] = Field(
        ..., 
        description="Independent and dependent variables"
    )
    core_assumptions: List[str] = Field(
        ..., 
        description="Core assumptions underlying the hypothesis"
    )
    status: str = Field(default="unverified", description="Current status of hypothesis")


class ProtocolResponse(BaseModel):
    """Response model for the generated protocol"""
    protocol_id: str
    linked_hypothesis_id: str
    key_premises: List[Dict[str, Any]]
    validation_steps: List[Dict[str, Any]]
    feasibility_assessment: Dict[str, Any]
    status: str
    created_at: str


@app.get("/")
async def root():
    """Root endpoint for health check"""
    return {
        "agent": "Agent 2: Experiment Designer",
        "status": "active",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}


@app.post("/design-experiment", response_model=ProtocolResponse)
async def design_experiment(
    hypothesis: HypothesisInput,
    background_tasks: BackgroundTasks
):
    """
    Main endpoint that accepts hypothesis JSON from Agent 1 and designs an experiment.
    
    Args:
        hypothesis: The hypothesis data from Agent 1
        background_tasks: FastAPI background tasks for async operations
        
    Returns:
        ProtocolResponse: The generated experiment protocol
    """
    try:
        logger.info(f"Received hypothesis {hypothesis.hypothesis_id} for experiment design")
        
        # Step 1: Decompose the hypothesis into key premises
        logger.info("Decomposing hypothesis into key premises...")
        key_premises = decomposer.decompose_hypothesis(
            statement=hypothesis.statement,
            variables=hypothesis.key_variables,
            assumptions=hypothesis.core_assumptions
        )
        
        # Step 2: Generate protocol for testing each premise
        logger.info("Generating experiment protocol...")
        protocol = protocol_gen.generate_protocol(
            hypothesis_id=hypothesis.hypothesis_id,
            key_premises=key_premises,
            hypothesis_statement=hypothesis.statement
        )
        
        # Step 3: Assess feasibility
        logger.info("Assessing protocol feasibility...")
        feasibility = protocol_gen.assess_feasibility(protocol)
        protocol['feasibility_assessment'] = feasibility
        
        # Step 4: Schedule background collaboration tasks
        background_tasks.add_task(
            collab_manager.confirm_protocol_with_hypothesizer,
            protocol
        )
        
        # Extract requirements for Agent 3
        requirements = protocol_gen.extract_requirements(protocol)
        background_tasks.add_task(
            collab_manager.check_build_feasibility,
            requirements
        )
        
        # Prepare response
        response = ProtocolResponse(
            protocol_id=protocol['protocol_id'],
            linked_hypothesis_id=protocol['linked_hypothesis_id'],
            key_premises=protocol['key_premises'],
            validation_steps=protocol['validation_steps'],
            feasibility_assessment=protocol['feasibility_assessment'],
            status=protocol['status'],
            created_at=protocol['created_at']
        )
        
        logger.info(f"Successfully designed experiment protocol {protocol['protocol_id']}")
        return response
        
    except Exception as e:
        logger.error(f"Error designing experiment: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to design experiment: {str(e)}")


@app.post("/update-protocol")
async def update_protocol(protocol_id: str, updates: Dict[str, Any]):
    """
    Endpoint to update an existing protocol based on feedback from other agents.
    
    Args:
        protocol_id: The ID of the protocol to update
        updates: Dictionary containing the updates to apply
        
    Returns:
        Updated protocol information
    """
    try:
        logger.info(f"Updating protocol {protocol_id}")
        # This would interact with a database or state management system
        # For now, return a placeholder response
        return {
            "protocol_id": protocol_id,
            "status": "updated",
            "updates_applied": updates,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error updating protocol: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to update protocol: {str(e)}")


def main():
    """Main function to run the FastAPI server"""
    logger.info("Starting Agent 2: Experiment Designer...")
    uvicorn.run(
        "agents.agent2.main:app",
        host="0.0.0.0",
        port=8002,
        reload=True,
        log_level="info"
    )


if __name__ == "__main__":
    main()
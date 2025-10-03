"""
Test script for Agent 2: Experiment Designer
Demonstrates the functionality without running the FastAPI server
"""
import json
import asyncio
from datetime import datetime
from hypothesis_decomposer import HypothesisDecomposer
from protocol_generator import ProtocolGenerator
from collaboration_manager import CollaborationManager


async def test_agent2():
    """Test the Agent 2 functionality with a sample hypothesis"""
    
    print("=" * 80)
    print("AGENT 2: EXPERIMENT DESIGNER - TEST DEMONSTRATION")
    print("=" * 80)
    
    # Sample hypothesis from Agent 1 (matching the format from agent1)
    sample_hypothesis = {
        "hypothesis_id": "test-hypothesis-001",
        "statement": "If we change the temperature, then we will observe a change in the reaction rate, because higher temperatures increase molecular kinetic energy.",
        "key_variables": {
            "independent": ["temperature"],
            "dependent": ["reaction rate"]
        },
        "core_assumptions": [
            "higher temperatures increase molecular kinetic energy",
            "increased kinetic energy leads to more frequent collisions",
            "reaction rate is measurable with available equipment"
        ],
        "status": "unverified"
    }
    
    print("\n📥 RECEIVED HYPOTHESIS FROM AGENT 1:")
    print("-" * 40)
    print(json.dumps(sample_hypothesis, indent=2))
    
    # Initialize components
    decomposer = HypothesisDecomposer()
    protocol_gen = ProtocolGenerator()
    collab_manager = CollaborationManager()
    
    # Step 1: Decompose the hypothesis
    print("\n🔍 STEP 1: DECOMPOSING HYPOTHESIS INTO KEY PREMISES")
    print("-" * 40)
    key_premises = decomposer.decompose_hypothesis(
        statement=sample_hypothesis["statement"],
        variables=sample_hypothesis["key_variables"],
        assumptions=sample_hypothesis["core_assumptions"]
    )
    
    print(f"Identified {len(key_premises)} key premises:")
    for premise in key_premises[:5]:  # Show first 5 premises
        print(f"  • {premise['premise_id']}: {premise['description']}")
        print(f"    Type: {premise['type']}, Priority: {premise['priority']}")
    
    if len(key_premises) > 5:
        print(f"  ... and {len(key_premises) - 5} more premises")
    
    # Step 2: Generate protocol
    print("\n🧪 STEP 2: GENERATING EXPERIMENTAL PROTOCOL")
    print("-" * 40)
    protocol = protocol_gen.generate_protocol(
        hypothesis_id=sample_hypothesis["hypothesis_id"],
        key_premises=key_premises,
        hypothesis_statement=sample_hypothesis["statement"]
    )
    
    print(f"Protocol ID: {protocol['protocol_id']}")
    print(f"Linked Hypothesis: {protocol['linked_hypothesis_id']}")
    print(f"Validation Steps: {len(protocol['validation_steps'])}")
    print(f"Estimated Timeline: {protocol['timeline']['total_estimated_days']} days")
    
    print("\n📋 Validation Steps Overview:")
    for i, step in enumerate(protocol['validation_steps'][:3], 1):
        print(f"  {i}. {step['description']}")
        print(f"     - Type: {step['type']}")
        print(f"     - Duration: {step['estimated_duration']} days")
    
    # Step 3: Assess feasibility
    print("\n✅ STEP 3: ASSESSING PROTOCOL FEASIBILITY")
    print("-" * 40)
    feasibility = protocol_gen.assess_feasibility(protocol)
    protocol['feasibility_assessment'] = feasibility
    
    print(f"Overall Feasibility Score: {feasibility['overall_feasibility_score']:.1f}/100")
    print(f"Feasibility Rating: {feasibility['feasibility_rating']}")
    print(f"Go/No-Go Recommendation: {feasibility['go_no_go_recommendation']}")
    
    print("\nFeasibility Breakdown:")
    print(f"  • Resource Feasibility: {feasibility['resource_feasibility']:.1f}/100")
    print(f"  • Timeline Feasibility: {feasibility['timeline_feasibility']:.1f}/100")
    print(f"  • Technical Feasibility: {feasibility['technical_feasibility']:.1f}/100")
    print(f"  • Risk Level: {feasibility['risk_level']:.1f}/100")
    
    if feasibility['recommendations']:
        print("\n📝 Recommendations:")
        for rec in feasibility['recommendations']:
            print(f"  • {rec}")
    
    # Step 4: Extract requirements for Agent 3
    print("\n🔧 STEP 4: EXTRACTING REQUIREMENTS FOR AGENT 3")
    print("-" * 40)
    requirements = protocol_gen.extract_requirements(protocol)
    print(f"Extracted {len(requirements)} requirements")
    
    # Group requirements by category
    req_by_category = {}
    for req in requirements:
        category = req['category']
        if category not in req_by_category:
            req_by_category[category] = []
        req_by_category[category].append(req['item'])
    
    print("\nRequirements by Category:")
    for category, items in req_by_category.items():
        print(f"  • {category}: {len(items)} items")
        for item in items[:2]:  # Show first 2 items
            print(f"    - {item}")
    
    # Step 5: Collaborate with other agents
    print("\n🤝 STEP 5: INITIATING COLLABORATION WITH OTHER AGENTS")
    print("-" * 40)
    
    # Send protocol to Agent 1 for confirmation
    print("\nSending protocol to Agent 1 for confirmation...")
    confirmation_response = await collab_manager.confirm_protocol_with_hypothesizer(protocol)
    print(f"Agent 1 Response: {confirmation_response['feedback']['approval_status']}")
    if confirmation_response['feedback'].get('notes'):
        print(f"Notes: {confirmation_response['feedback']['notes']}")
    
    # Check feasibility with Agent 3
    print("\nChecking build feasibility with Agent 3...")
    feasibility_response = await collab_manager.check_build_feasibility(requirements)
    print(f"Agent 3 Response: {feasibility_response['overall_feasibility']}")
    print(f"Feasibility Score: {feasibility_response['feasibility_score']}/100")
    
    if feasibility_response.get('recommendations'):
        print("\nAgent 3 Recommendations:")
        for rec in feasibility_response['recommendations'][:2]:
            print(f"  • {rec}")
    
    # Final summary
    print("\n" + "=" * 80)
    print("EXPERIMENT DESIGN COMPLETE")
    print("=" * 80)
    print(f"\n✅ Protocol {protocol['protocol_id']} is ready for implementation")
    print(f"   - {len(key_premises)} premises to test")
    print(f"   - {len(protocol['validation_steps'])} validation steps")
    print(f"   - {protocol['timeline']['total_estimated_days']} days estimated duration")
    print(f"   - Feasibility: {feasibility['feasibility_rating']}")
    print(f"   - Status: {protocol['status']}")
    
    return protocol


if __name__ == "__main__":
    # Run the test
    asyncio.run(test_agent2())
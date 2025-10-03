import json
from .models import Protocol, FeasibilityAssessment
from .tools import google_search

def confirm_protocol_with_hypothesizer(protocol: Protocol) -> bool:
    """
    Simulates confirming the generated protocol with Agent 1 (Hypothesizer).
    Placeholder implementation.
    """
    print(f"CONFIRMING PROTOCOL WITH HYPOTHESIZER (Agent 1): {protocol.protocol_id}")
    # In a real scenario, this would involve an API call or message queue
    return True

def check_build_feasibility(protocol: Protocol) -> FeasibilityAssessment:
    """
    Checks the build feasibility of the protocol by searching for required
    data, tools, and models.
    """
    print(f"CHECKING BUILD FEASIBILITY for protocol: {protocol.protocol_id}")
    
    # Default values
    data_obtainability = 'UNAVAILABLE'
    tools_availability = 'REQUIRES_DEVELOPMENT'
    confidence_score = 0.3 # Start with a low confidence
    
    # Search for public datasets
    search_query_data = f"public datasets for {protocol.metadata.get('topic', 'general research')}"
    search_results_data = google_search(search_query_data)
    if json.loads(search_results_data)["items"]:
        data_obtainability = 'PUBLIC'
        confidence_score += 0.3
        
    # Search for open-source tools
    search_query_tools = f"python libraries for {protocol.metadata.get('analysis_type', 'data analysis')}"
    search_results_tools = google_search(search_query_tools)
    if json.loads(search_results_tools)["items"]:
        tools_availability = 'OPEN_SOURCE'
        confidence_score += 0.4
        
    # Generate summary
    summary = (
        f"Feasibility assessed with a confidence of {confidence_score:.2f}. "
        f"Data is considered {data_obtainability.lower()} and tools are {tools_availability.lower()}."
    )
    
    return FeasibilityAssessment(
        data_obtainability=data_obtainability,
        tools_availability=tools_availability,
        confidence_score=min(confidence_score, 1.0),
        summary=summary,
    )

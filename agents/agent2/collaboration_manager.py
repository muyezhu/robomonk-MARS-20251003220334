"""
Collaboration Manager Module
Handles communication and collaboration with other agents
"""
import logging
import json
import asyncio
from typing import Dict, List, Any, Optional
from datetime import datetime
import uuid

logger = logging.getLogger(__name__)


class CollaborationManager:
    """
    Manages collaboration interfaces with Agent 1 (Hypothesis Builder) and Agent 3 (Experiment Builder).
    These are placeholder implementations that will be replaced with actual API calls
    or message queue integrations in production.
    """
    
    def __init__(self):
        self.agent1_endpoint = "http://localhost:8001"  # Placeholder for Agent 1 endpoint
        self.agent3_endpoint = "http://localhost:8003"  # Placeholder for Agent 3 endpoint
        self.communication_log = []
        self.pending_confirmations = {}
        self.feasibility_checks = {}
    
    async def confirm_protocol_with_hypothesizer(self, protocol_json: Dict[str, Any]) -> Dict[str, Any]:
        """
        Placeholder function to communicate the drafted protocol back to Agent 1.
        In production, this would make an actual API call to Agent 1.
        
        Args:
            protocol_json: The generated protocol to confirm with Agent 1
            
        Returns:
            Confirmation response from Agent 1
        """
        try:
            logger.info(f"Sending protocol {protocol_json['protocol_id']} to Agent 1 for confirmation")
            
            # Log the communication attempt
            communication_record = {
                'communication_id': str(uuid.uuid4()),
                'timestamp': datetime.now().isoformat(),
                'direction': 'agent2_to_agent1',
                'message_type': 'protocol_confirmation_request',
                'protocol_id': protocol_json['protocol_id'],
                'hypothesis_id': protocol_json['linked_hypothesis_id']
            }
            self.communication_log.append(communication_record)
            
            # Simulate API call preparation
            confirmation_request = {
                'request_id': str(uuid.uuid4()),
                'protocol_id': protocol_json['protocol_id'],
                'hypothesis_id': protocol_json['linked_hypothesis_id'],
                'protocol_summary': {
                    'key_premises_count': len(protocol_json.get('key_premises', [])),
                    'validation_steps_count': len(protocol_json.get('validation_steps', [])),
                    'estimated_timeline_days': protocol_json.get('timeline', {}).get('total_estimated_days'),
                    'feasibility_rating': protocol_json.get('feasibility_assessment', {}).get('feasibility_rating'),
                    'success_criteria': protocol_json.get('success_criteria', [])
                },
                'full_protocol': protocol_json,
                'request_timestamp': datetime.now().isoformat()
            }
            
            # Store in pending confirmations
            self.pending_confirmations[confirmation_request['request_id']] = {
                'status': 'pending',
                'sent_at': datetime.now().isoformat(),
                'protocol_id': protocol_json['protocol_id'],
                'request_data': confirmation_request
            }
            
            # TODO: In production, make actual HTTP request to Agent 1
            # Example:
            # async with aiohttp.ClientSession() as session:
            #     async with session.post(
            #         f"{self.agent1_endpoint}/confirm-protocol",
            #         json=confirmation_request
            #     ) as response:
            #         result = await response.json()
            
            # Simulated response from Agent 1
            simulated_response = {
                'request_id': confirmation_request['request_id'],
                'confirmation_status': 'acknowledged',
                'feedback': {
                    'protocol_alignment': 'high',
                    'suggested_modifications': [],
                    'approval_status': 'approved_with_notes',
                    'notes': 'Protocol aligns well with hypothesis. Consider adding control for environmental factors.'
                },
                'response_timestamp': datetime.now().isoformat()
            }
            
            # Update pending confirmation
            self.pending_confirmations[confirmation_request['request_id']]['status'] = 'confirmed'
            self.pending_confirmations[confirmation_request['request_id']]['response'] = simulated_response
            
            logger.info(f"Received confirmation from Agent 1 for protocol {protocol_json['protocol_id']}")
            logger.info(f"Confirmation details: {json.dumps(simulated_response, indent=2)}")
            
            return simulated_response
            
        except Exception as e:
            logger.error(f"Error confirming protocol with Agent 1: {str(e)}", exc_info=True)
            return {
                'error': str(e),
                'confirmation_status': 'failed',
                'timestamp': datetime.now().isoformat()
            }
    
    async def check_build_feasibility(self, requirements_list: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Placeholder function to send requirements list to Agent 3 for practical feasibility check.
        In production, this would make an actual API call to Agent 3.
        
        Args:
            requirements_list: List of required data and tools for the experiment
            
        Returns:
            Feasibility check response from Agent 3
        """
        try:
            logger.info(f"Sending {len(requirements_list)} requirements to Agent 3 for feasibility check")
            
            # Log the communication attempt
            communication_record = {
                'communication_id': str(uuid.uuid4()),
                'timestamp': datetime.now().isoformat(),
                'direction': 'agent2_to_agent3',
                'message_type': 'feasibility_check_request',
                'requirements_count': len(requirements_list)
            }
            self.communication_log.append(communication_record)
            
            # Prepare feasibility check request
            feasibility_request = {
                'request_id': str(uuid.uuid4()),
                'requirements': requirements_list,
                'requirements_summary': self._summarize_requirements(requirements_list),
                'priority_assessment': self._assess_priority(requirements_list),
                'request_timestamp': datetime.now().isoformat()
            }
            
            # Store in feasibility checks
            self.feasibility_checks[feasibility_request['request_id']] = {
                'status': 'pending',
                'sent_at': datetime.now().isoformat(),
                'requirements_count': len(requirements_list),
                'request_data': feasibility_request
            }
            
            # TODO: In production, make actual HTTP request to Agent 3
            # Example:
            # async with aiohttp.ClientSession() as session:
            #     async with session.post(
            #         f"{self.agent3_endpoint}/check-feasibility",
            #         json=feasibility_request
            #     ) as response:
            #         result = await response.json()
            
            # Simulated response from Agent 3
            simulated_response = {
                'request_id': feasibility_request['request_id'],
                'overall_feasibility': 'feasible_with_modifications',
                'feasibility_score': 75,
                'detailed_assessment': self._simulate_detailed_assessment(requirements_list),
                'resource_availability': {
                    'immediately_available': self._count_by_category(requirements_list, ['software', 'data']),
                    'requires_acquisition': self._count_by_category(requirements_list, ['tools']),
                    'requires_development': self._count_by_category(requirements_list, ['validation_tool'])
                },
                'estimated_preparation_time': self._estimate_preparation_time(requirements_list),
                'recommendations': [
                    "Consider using existing statistical software packages",
                    "Some measurement tools may need calibration",
                    "Data collection infrastructure is partially available"
                ],
                'alternative_solutions': self._suggest_alternatives(requirements_list),
                'response_timestamp': datetime.now().isoformat()
            }
            
            # Update feasibility check record
            self.feasibility_checks[feasibility_request['request_id']]['status'] = 'completed'
            self.feasibility_checks[feasibility_request['request_id']]['response'] = simulated_response
            
            logger.info(f"Received feasibility assessment from Agent 3")
            logger.info(f"Feasibility score: {simulated_response['feasibility_score']}")
            logger.info(f"Overall assessment: {simulated_response['overall_feasibility']}")
            
            return simulated_response
            
        except Exception as e:
            logger.error(f"Error checking feasibility with Agent 3: {str(e)}", exc_info=True)
            return {
                'error': str(e),
                'overall_feasibility': 'check_failed',
                'timestamp': datetime.now().isoformat()
            }
    
    def _summarize_requirements(self, requirements_list: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Summarize requirements for easier assessment.
        
        Args:
            requirements_list: List of requirements
            
        Returns:
            Summary dictionary
        """
        categories = {}
        for req in requirements_list:
            category = req.get('category', 'other')
            if category not in categories:
                categories[category] = []
            categories[category].append(req.get('item', 'unknown'))
        
        return {
            'total_requirements': len(requirements_list),
            'categories': list(categories.keys()),
            'by_category': {k: len(v) for k, v in categories.items()},
            'unique_items': len(set(req.get('item') for req in requirements_list))
        }
    
    def _assess_priority(self, requirements_list: List[Dict[str, Any]]) -> Dict[str, int]:
        """
        Assess priority distribution of requirements.
        
        Args:
            requirements_list: List of requirements
            
        Returns:
            Priority distribution
        """
        priority_counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
        
        for req in requirements_list:
            priority = req.get('priority', 'medium')
            if priority in priority_counts:
                priority_counts[priority] += 1
            else:
                priority_counts['medium'] += 1
        
        return priority_counts
    
    def _simulate_detailed_assessment(self, requirements_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Simulate detailed assessment of each requirement.
        
        Args:
            requirements_list: List of requirements
            
        Returns:
            Detailed assessment for each requirement
        """
        assessments = []
        
        for req in requirements_list[:5]:  # Limit to first 5 for simulation
            assessment = {
                'requirement_id': req.get('requirement_id'),
                'item': req.get('item'),
                'category': req.get('category'),
                'availability': self._simulate_availability(req),
                'estimated_cost': self._simulate_cost(req),
                'preparation_time_days': self._simulate_prep_time(req),
                'alternatives_available': self._has_alternatives(req)
            }
            assessments.append(assessment)
        
        return assessments
    
    def _simulate_availability(self, requirement: Dict[str, Any]) -> str:
        """
        Simulate availability status for a requirement.
        
        Args:
            requirement: Single requirement
            
        Returns:
            Availability status
        """
        category = requirement.get('category', '')
        
        if category == 'software':
            return 'immediately_available'
        elif category == 'data':
            return 'partially_available'
        elif category == 'tools':
            return 'requires_acquisition'
        else:
            return 'requires_development'
    
    def _simulate_cost(self, requirement: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simulate cost estimation for a requirement.
        
        Args:
            requirement: Single requirement
            
        Returns:
            Cost estimation
        """
        category = requirement.get('category', '')
        
        cost_map = {
            'software': {'amount': 0, 'currency': 'USD', 'type': 'license'},
            'data': {'amount': 100, 'currency': 'USD', 'type': 'acquisition'},
            'tools': {'amount': 500, 'currency': 'USD', 'type': 'purchase'},
            'validation_tool': {'amount': 200, 'currency': 'USD', 'type': 'development'}
        }
        
        return cost_map.get(category, {'amount': 100, 'currency': 'USD', 'type': 'estimated'})
    
    def _simulate_prep_time(self, requirement: Dict[str, Any]) -> int:
        """
        Simulate preparation time for a requirement.
        
        Args:
            requirement: Single requirement
            
        Returns:
            Preparation time in days
        """
        category = requirement.get('category', '')
        
        time_map = {
            'software': 1,
            'data': 3,
            'tools': 5,
            'validation_tool': 7,
            'personnel': 10
        }
        
        return time_map.get(category, 3)
    
    def _has_alternatives(self, requirement: Dict[str, Any]) -> bool:
        """
        Check if alternatives are available for a requirement.
        
        Args:
            requirement: Single requirement
            
        Returns:
            Boolean indicating if alternatives exist
        """
        # Simulate that software and data usually have alternatives
        return requirement.get('category') in ['software', 'data']
    
    def _count_by_category(self, requirements_list: List[Dict[str, Any]], categories: List[str]) -> int:
        """
        Count requirements in specific categories.
        
        Args:
            requirements_list: List of requirements
            categories: Categories to count
            
        Returns:
            Count of requirements in specified categories
        """
        return sum(
            1 for req in requirements_list 
            if req.get('category') in categories
        )
    
    def _estimate_preparation_time(self, requirements_list: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Estimate total preparation time for all requirements.
        
        Args:
            requirements_list: List of requirements
            
        Returns:
            Preparation time estimate
        """
        total_days = sum(self._simulate_prep_time(req) for req in requirements_list)
        
        # Assume some parallelization is possible
        parallel_factor = 0.6
        adjusted_days = int(total_days * parallel_factor)
        
        return {
            'sequential_days': total_days,
            'parallel_days': adjusted_days,
            'critical_path_days': max(self._simulate_prep_time(req) for req in requirements_list) if requirements_list else 0,
            'confidence': 'medium'
        }
    
    def _suggest_alternatives(self, requirements_list: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """
        Suggest alternative solutions for requirements.
        
        Args:
            requirements_list: List of requirements
            
        Returns:
            List of alternative suggestions
        """
        alternatives = []
        
        # Check for common patterns and suggest alternatives
        categories = set(req.get('category') for req in requirements_list)
        
        if 'tools' in categories:
            alternatives.append({
                'original': 'specialized_measurement_tools',
                'alternative': 'general_purpose_sensors_with_calibration',
                'trade_off': 'Slightly lower precision but more cost-effective'
            })
        
        if 'validation_tool' in categories:
            alternatives.append({
                'original': 'custom_validation_software',
                'alternative': 'existing_statistical_packages',
                'trade_off': 'May require data format conversion'
            })
        
        if 'data' in categories:
            alternatives.append({
                'original': 'primary_data_collection',
                'alternative': 'existing_datasets_with_similar_characteristics',
                'trade_off': 'Less control over data collection conditions'
            })
        
        return alternatives
    
    async def notify_protocol_update(self, protocol_id: str, update_type: str, update_data: Dict[str, Any]) -> None:
        """
        Notify other agents about protocol updates.
        
        Args:
            protocol_id: ID of the updated protocol
            update_type: Type of update (e.g., 'feasibility_updated', 'validation_complete')
            update_data: Data about the update
        """
        try:
            logger.info(f"Notifying agents about {update_type} for protocol {protocol_id}")
            
            notification = {
                'notification_id': str(uuid.uuid4()),
                'protocol_id': protocol_id,
                'update_type': update_type,
                'update_data': update_data,
                'timestamp': datetime.now().isoformat()
            }
            
            # Log the notification
            self.communication_log.append({
                'communication_id': notification['notification_id'],
                'timestamp': notification['timestamp'],
                'direction': 'broadcast',
                'message_type': 'protocol_update_notification',
                'protocol_id': protocol_id,
                'update_type': update_type
            })
            
            # TODO: In production, send notifications via message queue or webhooks
            logger.info(f"Protocol update notification sent: {update_type}")
            
        except Exception as e:
            logger.error(f"Error sending protocol update notification: {str(e)}", exc_info=True)
    
    def get_communication_history(self, filter_by: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """
        Retrieve communication history with optional filtering.
        
        Args:
            filter_by: Optional filter criteria
            
        Returns:
            Filtered communication history
        """
        if not filter_by:
            return self.communication_log
        
        filtered_log = self.communication_log
        
        if 'direction' in filter_by:
            filtered_log = [
                log for log in filtered_log 
                if log.get('direction') == filter_by['direction']
            ]
        
        if 'message_type' in filter_by:
            filtered_log = [
                log for log in filtered_log 
                if log.get('message_type') == filter_by['message_type']
            ]
        
        if 'protocol_id' in filter_by:
            filtered_log = [
                log for log in filtered_log 
                if log.get('protocol_id') == filter_by['protocol_id']
            ]
        
        return filtered_log
    
    def get_pending_confirmations(self) -> List[Dict[str, Any]]:
        """
        Get list of pending confirmations from Agent 1.
        
        Returns:
            List of pending confirmations
        """
        return [
            conf for conf in self.pending_confirmations.values() 
            if conf['status'] == 'pending'
        ]
    
    def get_feasibility_checks_status(self) -> Dict[str, Any]:
        """
        Get status of all feasibility checks.
        
        Returns:
            Summary of feasibility check statuses
        """
        total = len(self.feasibility_checks)
        pending = sum(1 for check in self.feasibility_checks.values() if check['status'] == 'pending')
        completed = sum(1 for check in self.feasibility_checks.values() if check['status'] == 'completed')
        
        return {
            'total_checks': total,
            'pending': pending,
            'completed': completed,
            'success_rate': (completed / total * 100) if total > 0 else 0,
            'checks': self.feasibility_checks
        }
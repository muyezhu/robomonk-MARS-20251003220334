"""
Protocol Generator Module
Generates experimental protocols based on decomposed premises
"""
import logging
import uuid
from typing import Dict, List, Any
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class ProtocolGenerator:
    """
    Generates structured experimental protocols for testing hypothesis premises.
    """
    
    def __init__(self):
        self.protocol_templates = {
            'manipulation_feasibility': self._generate_manipulation_protocol,
            'measurement_feasibility': self._generate_measurement_protocol,
            'causal_relationship': self._generate_causal_protocol,
            'correlation_existence': self._generate_correlation_protocol,
            'assumption_validity': self._generate_assumption_protocol,
            'variable_validity': self._generate_variable_protocol
        }
    
    def generate_protocol(
        self, 
        hypothesis_id: str, 
        key_premises: List[Dict[str, Any]],
        hypothesis_statement: str
    ) -> Dict[str, Any]:
        """
        Generate a complete experimental protocol based on key premises.
        
        Args:
            hypothesis_id: ID of the linked hypothesis
            key_premises: List of key premises to test
            hypothesis_statement: Original hypothesis statement
            
        Returns:
            Complete protocol dictionary
        """
        logger.info(f"Generating protocol for hypothesis {hypothesis_id}")
        
        protocol_id = str(uuid.uuid4())
        
        # Generate validation steps for each premise
        validation_steps = []
        for premise in key_premises:
            step = self._generate_validation_step(premise)
            validation_steps.append(step)
        
        # Create the protocol structure
        protocol = {
            'protocol_id': protocol_id,
            'linked_hypothesis_id': hypothesis_id,
            'hypothesis_statement': hypothesis_statement,
            'key_premises': key_premises,
            'validation_steps': validation_steps,
            'experimental_design': self._generate_experimental_design(key_premises),
            'required_resources': self._identify_required_resources(validation_steps),
            'timeline': self._estimate_timeline(validation_steps),
            'success_criteria': self._define_success_criteria(key_premises),
            'risk_assessment': self._assess_risks(validation_steps),
            'status': 'draft',
            'created_at': datetime.now().isoformat()
        }
        
        logger.info(f"Generated protocol {protocol_id} with {len(validation_steps)} validation steps")
        return protocol
    
    def _generate_validation_step(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a validation step for a specific premise.
        
        Args:
            premise: The premise to validate
            
        Returns:
            Validation step dictionary
        """
        premise_type = premise.get('type', 'default')
        
        # Use appropriate template based on premise type
        if premise_type in self.protocol_templates:
            step = self.protocol_templates[premise_type](premise)
        else:
            step = self._generate_default_protocol(premise)
        
        # Add common fields
        step.update({
            'step_id': str(uuid.uuid4()),
            'premise_id': premise.get('premise_id'),
            'priority': premise.get('priority', 'medium'),
            'estimated_duration': self._estimate_step_duration(step)
        })
        
        return step
    
    def _generate_manipulation_protocol(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate protocol for testing manipulation feasibility.
        
        Args:
            premise: The manipulation premise
            
        Returns:
            Manipulation protocol step
        """
        return {
            'type': 'manipulation_test',
            'description': f"Test manipulation feasibility: {premise['description']}",
            'procedure': [
                "Define manipulation levels/conditions",
                "Establish control condition",
                "Develop manipulation procedure",
                "Test manipulation on pilot sample",
                "Verify manipulation effectiveness"
            ],
            'required_tools': ['experimental_setup', 'control_mechanisms'],
            'success_metrics': ['manipulation_check_passed', 'control_stability'],
            'data_collection': {
                'type': 'manipulation_verification',
                'measures': ['manipulation_strength', 'consistency']
            }
        }
    
    def _generate_measurement_protocol(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate protocol for testing measurement feasibility.
        
        Args:
            premise: The measurement premise
            
        Returns:
            Measurement protocol step
        """
        return {
            'type': 'measurement_test',
            'description': f"Test measurement feasibility: {premise['description']}",
            'procedure': [
                "Select measurement instruments",
                "Calibrate instruments",
                "Conduct reliability testing",
                "Validate measurement accuracy",
                "Establish measurement protocol"
            ],
            'required_tools': ['measurement_instruments', 'calibration_tools'],
            'success_metrics': ['reliability_coefficient', 'validity_score'],
            'data_collection': {
                'type': 'measurement_validation',
                'measures': ['accuracy', 'precision', 'reliability']
            }
        }
    
    def _generate_causal_protocol(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate protocol for testing causal relationships.
        
        Args:
            premise: The causal premise
            
        Returns:
            Causal testing protocol step
        """
        return {
            'type': 'causal_test',
            'description': f"Test causal relationship: {premise['description']}",
            'procedure': [
                "Randomly assign subjects to conditions",
                "Apply manipulation to treatment group",
                "Maintain control group",
                "Measure outcomes in both groups",
                "Compare outcomes statistically",
                "Check for confounding variables"
            ],
            'required_tools': ['randomization_tool', 'statistical_software'],
            'success_metrics': ['effect_size', 'p_value', 'confidence_interval'],
            'data_collection': {
                'type': 'experimental_data',
                'measures': ['treatment_effect', 'control_baseline', 'confounders']
            }
        }
    
    def _generate_correlation_protocol(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate protocol for testing correlations.
        
        Args:
            premise: The correlation premise
            
        Returns:
            Correlation testing protocol step
        """
        return {
            'type': 'correlation_test',
            'description': f"Test correlation: {premise['description']}",
            'procedure': [
                "Define variables to measure",
                "Collect data on all variables",
                "Check data quality and outliers",
                "Calculate correlation coefficients",
                "Test statistical significance",
                "Examine scatter plots"
            ],
            'required_tools': ['data_collection_tools', 'statistical_software'],
            'success_metrics': ['correlation_coefficient', 'p_value', 'r_squared'],
            'data_collection': {
                'type': 'observational_data',
                'measures': ['variable_values', 'sample_size']
            }
        }
    
    def _generate_assumption_protocol(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate protocol for testing assumptions.
        
        Args:
            premise: The assumption premise
            
        Returns:
            Assumption testing protocol step
        """
        return {
            'type': 'assumption_test',
            'description': f"Test assumption: {premise['description']}",
            'procedure': [
                "Identify testable implications of assumption",
                "Design specific tests for each implication",
                "Collect supporting or refuting evidence",
                "Evaluate evidence strength",
                "Draw conclusions about assumption validity"
            ],
            'required_tools': ['literature_review', 'empirical_tests'],
            'success_metrics': ['evidence_support_level', 'consistency_score'],
            'data_collection': {
                'type': 'mixed_evidence',
                'measures': ['supporting_evidence', 'contradicting_evidence']
            }
        }
    
    def _generate_variable_protocol(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate protocol for testing variable validity.
        
        Args:
            premise: The variable premise
            
        Returns:
            Variable testing protocol step
        """
        return {
            'type': 'variable_validation',
            'description': f"Validate variable: {premise['description']}",
            'procedure': [
                "Define variable operationally",
                "Establish measurement criteria",
                "Test variable range and distribution",
                "Check for floor/ceiling effects",
                "Validate against known standards"
            ],
            'required_tools': ['measurement_tools', 'validation_standards'],
            'success_metrics': ['validity_score', 'reliability_score'],
            'data_collection': {
                'type': 'variable_assessment',
                'measures': ['range', 'distribution', 'validity_indicators']
            }
        }
    
    def _generate_default_protocol(self, premise: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate default protocol for unspecified premise types.
        
        Args:
            premise: The premise
            
        Returns:
            Default protocol step
        """
        return {
            'type': 'general_test',
            'description': f"Test premise: {premise['description']}",
            'procedure': [
                "Define testable hypothesis",
                "Design appropriate test",
                "Collect data",
                "Analyze results",
                "Draw conclusions"
            ],
            'required_tools': ['general_tools'],
            'success_metrics': ['test_completion', 'data_quality'],
            'data_collection': {
                'type': 'general_data',
                'measures': ['test_results']
            }
        }
    
    def _generate_experimental_design(self, key_premises: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate overall experimental design based on premises.
        
        Args:
            key_premises: List of key premises
            
        Returns:
            Experimental design dictionary
        """
        # Determine design type based on premise types
        premise_types = [p.get('type', '') for p in key_premises]
        
        if 'causal_relationship' in premise_types:
            design_type = 'randomized_controlled_trial'
        elif 'correlation_existence' in premise_types:
            design_type = 'correlational_study'
        elif 'comparative' in ' '.join(premise_types):
            design_type = 'comparative_study'
        else:
            design_type = 'exploratory_study'
        
        return {
            'design_type': design_type,
            'sample_size_calculation': self._calculate_sample_size(design_type),
            'control_variables': self._identify_control_variables(key_premises),
            'randomization': design_type == 'randomized_controlled_trial',
            'blinding': self._determine_blinding_needs(design_type),
            'statistical_analysis_plan': self._create_analysis_plan(design_type)
        }
    
    def _identify_required_resources(self, validation_steps: List[Dict[str, Any]]) -> Dict[str, List[str]]:
        """
        Identify all required resources from validation steps.
        
        Args:
            validation_steps: List of validation steps
            
        Returns:
            Dictionary of required resources by category
        """
        resources = {
            'tools': [],
            'data_sources': [],
            'software': [],
            'personnel': [],
            'materials': []
        }
        
        for step in validation_steps:
            # Extract tools
            tools = step.get('required_tools', [])
            resources['tools'].extend(tools)
            
            # Determine data sources
            data_type = step.get('data_collection', {}).get('type', '')
            if data_type:
                resources['data_sources'].append(data_type)
            
            # Add standard software needs
            if step.get('type') in ['causal_test', 'correlation_test']:
                resources['software'].append('statistical_analysis_software')
            
            # Determine personnel needs
            if step.get('type') == 'manipulation_test':
                resources['personnel'].append('experiment_operator')
            if step.get('type') == 'measurement_test':
                resources['personnel'].append('measurement_specialist')
        
        # Remove duplicates
        for key in resources:
            resources[key] = list(set(resources[key]))
        
        return resources
    
    def _estimate_timeline(self, validation_steps: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Estimate timeline for protocol execution.
        
        Args:
            validation_steps: List of validation steps
            
        Returns:
            Timeline dictionary
        """
        total_duration = 0
        critical_path = []
        
        for step in validation_steps:
            duration = step.get('estimated_duration', 1)
            total_duration += duration
            
            if step.get('priority') in ['critical', 'high']:
                critical_path.append({
                    'step_id': step.get('step_id'),
                    'duration': duration
                })
        
        return {
            'total_estimated_days': total_duration,
            'critical_path_days': sum(s['duration'] for s in critical_path),
            'parallel_execution_possible': total_duration > len(validation_steps),
            'phases': self._define_phases(validation_steps),
            'milestones': self._define_milestones(validation_steps)
        }
    
    def _estimate_step_duration(self, step: Dict[str, Any]) -> int:
        """
        Estimate duration for a single validation step in days.
        
        Args:
            step: Validation step
            
        Returns:
            Estimated duration in days
        """
        # Base estimates by step type
        duration_map = {
            'manipulation_test': 5,
            'measurement_test': 3,
            'causal_test': 10,
            'correlation_test': 7,
            'assumption_test': 4,
            'variable_validation': 3,
            'general_test': 5
        }
        
        base_duration = duration_map.get(step.get('type', 'general_test'), 5)
        
        # Adjust for complexity
        if len(step.get('procedure', [])) > 5:
            base_duration += 2
        
        return base_duration
    
    def _define_success_criteria(self, key_premises: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """
        Define success criteria for the protocol.
        
        Args:
            key_premises: List of key premises
            
        Returns:
            List of success criteria
        """
        criteria = []
        
        for premise in key_premises:
            if premise.get('priority') == 'critical':
                criteria.append({
                    'criterion': f"Premise {premise['premise_id']} validated",
                    'threshold': 'p < 0.05 or strong evidence',
                    'importance': 'critical'
                })
            elif premise.get('priority') == 'high':
                criteria.append({
                    'criterion': f"Premise {premise['premise_id']} supported",
                    'threshold': 'p < 0.10 or moderate evidence',
                    'importance': 'high'
                })
        
        # Add overall success criterion
        criteria.append({
            'criterion': 'Overall hypothesis support',
            'threshold': '>70% of critical premises validated',
            'importance': 'critical'
        })
        
        return criteria
    
    def _assess_risks(self, validation_steps: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, str]]]:
        """
        Assess risks associated with the protocol.
        
        Args:
            validation_steps: List of validation steps
            
        Returns:
            Risk assessment dictionary
        """
        risks = {
            'technical_risks': [],
            'resource_risks': [],
            'validity_risks': []
        }
        
        for step in validation_steps:
            step_type = step.get('type', '')
            
            # Technical risks
            if step_type in ['manipulation_test', 'measurement_test']:
                risks['technical_risks'].append({
                    'risk': f"Equipment failure in {step_type}",
                    'likelihood': 'low',
                    'impact': 'medium',
                    'mitigation': 'Have backup equipment ready'
                })
            
            # Resource risks
            if step.get('estimated_duration', 0) > 7:
                risks['resource_risks'].append({
                    'risk': f"Time overrun in step {step.get('step_id')}",
                    'likelihood': 'medium',
                    'impact': 'medium',
                    'mitigation': 'Build buffer time into schedule'
                })
            
            # Validity risks
            if step_type == 'causal_test':
                risks['validity_risks'].append({
                    'risk': 'Confounding variables',
                    'likelihood': 'medium',
                    'impact': 'high',
                    'mitigation': 'Implement strict randomization and control'
                })
        
        return risks
    
    def _calculate_sample_size(self, design_type: str) -> Dict[str, Any]:
        """
        Calculate required sample size based on design type.
        
        Args:
            design_type: Type of experimental design
            
        Returns:
            Sample size calculation details
        """
        # Simplified sample size calculations
        sample_sizes = {
            'randomized_controlled_trial': 100,
            'correlational_study': 200,
            'comparative_study': 150,
            'exploratory_study': 50
        }
        
        return {
            'minimum_sample_size': sample_sizes.get(design_type, 100),
            'power_analysis': '0.80',
            'effect_size': 'medium',
            'alpha_level': '0.05',
            'calculation_method': 'standard_power_analysis'
        }
    
    def _identify_control_variables(self, key_premises: List[Dict[str, Any]]) -> List[str]:
        """
        Identify variables that need to be controlled.
        
        Args:
            key_premises: List of key premises
            
        Returns:
            List of control variables
        """
        control_vars = []
        
        for premise in key_premises:
            if 'confound' in premise.get('description', '').lower():
                control_vars.append('identified_confounders')
            if premise.get('type') == 'variable_independence':
                control_vars.append('inter-variable_dependencies')
        
        # Add standard controls
        control_vars.extend(['time_of_measurement', 'environmental_conditions'])
        
        return list(set(control_vars))
    
    def _determine_blinding_needs(self, design_type: str) -> Dict[str, bool]:
        """
        Determine blinding requirements based on design type.
        
        Args:
            design_type: Type of experimental design
            
        Returns:
            Blinding requirements
        """
        if design_type == 'randomized_controlled_trial':
            return {
                'single_blind': True,
                'double_blind': True,
                'triple_blind': False
            }
        else:
            return {
                'single_blind': False,
                'double_blind': False,
                'triple_blind': False
            }
    
    def _create_analysis_plan(self, design_type: str) -> Dict[str, Any]:
        """
        Create statistical analysis plan based on design type.
        
        Args:
            design_type: Type of experimental design
            
        Returns:
            Analysis plan
        """
        plans = {
            'randomized_controlled_trial': {
                'primary_analysis': 't-test or ANOVA',
                'secondary_analyses': ['effect_size_calculation', 'subgroup_analysis'],
                'assumptions_to_check': ['normality', 'homogeneity_of_variance']
            },
            'correlational_study': {
                'primary_analysis': 'correlation_analysis',
                'secondary_analyses': ['regression_analysis', 'partial_correlation'],
                'assumptions_to_check': ['linearity', 'normality']
            },
            'comparative_study': {
                'primary_analysis': 'comparative_statistics',
                'secondary_analyses': ['post_hoc_tests', 'effect_sizes'],
                'assumptions_to_check': ['independence', 'equal_variances']
            },
            'exploratory_study': {
                'primary_analysis': 'descriptive_statistics',
                'secondary_analyses': ['exploratory_data_analysis', 'pattern_identification'],
                'assumptions_to_check': ['data_quality', 'completeness']
            }
        }
        
        return plans.get(design_type, plans['exploratory_study'])
    
    def _define_phases(self, validation_steps: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Define execution phases for the protocol.
        
        Args:
            validation_steps: List of validation steps
            
        Returns:
            List of phases
        """
        phases = [
            {
                'phase': 'Preparation',
                'duration_days': 5,
                'activities': ['Resource acquisition', 'Team training', 'Pilot testing']
            },
            {
                'phase': 'Data Collection',
                'duration_days': sum(s.get('estimated_duration', 1) for s in validation_steps) * 0.6,
                'activities': ['Execute validation steps', 'Monitor data quality']
            },
            {
                'phase': 'Analysis',
                'duration_days': 10,
                'activities': ['Statistical analysis', 'Result interpretation']
            },
            {
                'phase': 'Reporting',
                'duration_days': 5,
                'activities': ['Prepare reports', 'Communicate findings']
            }
        ]
        
        return phases
    
    def _define_milestones(self, validation_steps: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """
        Define project milestones.
        
        Args:
            validation_steps: List of validation steps
            
        Returns:
            List of milestones
        """
        milestones = [
            {
                'milestone': 'Protocol approved',
                'target_day': 0,
                'deliverable': 'Approved protocol document'
            },
            {
                'milestone': 'Resources acquired',
                'target_day': 5,
                'deliverable': 'All tools and materials ready'
            },
            {
                'milestone': 'Data collection complete',
                'target_day': sum(s.get('estimated_duration', 1) for s in validation_steps) + 5,
                'deliverable': 'Complete dataset'
            },
            {
                'milestone': 'Analysis complete',
                'target_day': sum(s.get('estimated_duration', 1) for s in validation_steps) + 15,
                'deliverable': 'Statistical results'
            },
            {
                'milestone': 'Final report',
                'target_day': sum(s.get('estimated_duration', 1) for s in validation_steps) + 20,
                'deliverable': 'Complete experimental report'
            }
        ]
        
        return milestones
    
    def assess_feasibility(self, protocol: Dict[str, Any]) -> Dict[str, Any]:
        """
        Assess the feasibility of executing the protocol.
        
        Args:
            protocol: The generated protocol
            
        Returns:
            Feasibility assessment
        """
        logger.info(f"Assessing feasibility for protocol {protocol['protocol_id']}")
        
        # Calculate feasibility scores
        resource_score = self._assess_resource_feasibility(protocol['required_resources'])
        timeline_score = self._assess_timeline_feasibility(protocol['timeline'])
        technical_score = self._assess_technical_feasibility(protocol['validation_steps'])
        risk_score = self._assess_risk_level(protocol.get('risk_assessment', {}))
        
        overall_score = (resource_score + timeline_score + technical_score + (100 - risk_score)) / 4
        
        feasibility = {
            'overall_feasibility_score': overall_score,
            'resource_feasibility': resource_score,
            'timeline_feasibility': timeline_score,
            'technical_feasibility': technical_score,
            'risk_level': risk_score,
            'feasibility_rating': self._get_feasibility_rating(overall_score),
            'recommendations': self._generate_recommendations(
                resource_score, timeline_score, technical_score, risk_score
            ),
            'go_no_go_recommendation': 'GO' if overall_score >= 60 else 'NO-GO'
        }
        
        logger.info(f"Feasibility assessment complete: {feasibility['feasibility_rating']}")
        return feasibility
    
    def _assess_resource_feasibility(self, resources: Dict[str, List[str]]) -> float:
        """
        Assess resource feasibility.
        
        Args:
            resources: Required resources dictionary
            
        Returns:
            Resource feasibility score (0-100)
        """
        # Simple scoring based on resource complexity
        total_resources = sum(len(v) for v in resources.values())
        
        if total_resources <= 5:
            return 90.0
        elif total_resources <= 10:
            return 70.0
        elif total_resources <= 15:
            return 50.0
        else:
            return 30.0
    
    def _assess_timeline_feasibility(self, timeline: Dict[str, Any]) -> float:
        """
        Assess timeline feasibility.
        
        Args:
            timeline: Timeline dictionary
            
        Returns:
            Timeline feasibility score (0-100)
        """
        total_days = timeline.get('total_estimated_days', 0)
        
        if total_days <= 30:
            return 90.0
        elif total_days <= 60:
            return 70.0
        elif total_days <= 90:
            return 50.0
        else:
            return 30.0
    
    def _assess_technical_feasibility(self, validation_steps: List[Dict[str, Any]]) -> float:
        """
        Assess technical feasibility.
        
        Args:
            validation_steps: List of validation steps
            
        Returns:
            Technical feasibility score (0-100)
        """
        # Score based on complexity of procedures
        complex_steps = sum(
            1 for step in validation_steps 
            if len(step.get('procedure', [])) > 5
        )
        
        complexity_ratio = complex_steps / len(validation_steps) if validation_steps else 0
        
        return 100 * (1 - complexity_ratio * 0.5)
    
    def _assess_risk_level(self, risk_assessment: Dict[str, List[Dict[str, str]]]) -> float:
        """
        Assess overall risk level.
        
        Args:
            risk_assessment: Risk assessment dictionary
            
        Returns:
            Risk level score (0-100, higher is riskier)
        """
        total_risks = 0
        high_impact_risks = 0
        
        for risk_category in risk_assessment.values():
            total_risks += len(risk_category)
            high_impact_risks += sum(
                1 for risk in risk_category 
                if risk.get('impact') == 'high'
            )
        
        if total_risks == 0:
            return 10.0  # Low risk if no risks identified
        
        risk_score = (high_impact_risks / total_risks) * 50 + (total_risks * 5)
        return min(risk_score, 100.0)
    
    def _get_feasibility_rating(self, score: float) -> str:
        """
        Convert feasibility score to rating.
        
        Args:
            score: Overall feasibility score
            
        Returns:
            Feasibility rating string
        """
        if score >= 80:
            return 'Highly Feasible'
        elif score >= 60:
            return 'Feasible'
        elif score >= 40:
            return 'Marginally Feasible'
        else:
            return 'Not Feasible'
    
    def _generate_recommendations(
        self, 
        resource_score: float, 
        timeline_score: float, 
        technical_score: float, 
        risk_score: float
    ) -> List[str]:
        """
        Generate recommendations based on feasibility scores.
        
        Args:
            resource_score: Resource feasibility score
            timeline_score: Timeline feasibility score
            technical_score: Technical feasibility score
            risk_score: Risk level score
            
        Returns:
            List of recommendations
        """
        recommendations = []
        
        if resource_score < 60:
            recommendations.append("Consider reducing resource requirements or securing additional resources")
        
        if timeline_score < 60:
            recommendations.append("Consider extending timeline or parallelizing tasks")
        
        if technical_score < 60:
            recommendations.append("Simplify technical procedures or provide additional training")
        
        if risk_score > 60:
            recommendations.append("Implement additional risk mitigation strategies")
        
        if not recommendations:
            recommendations.append("Protocol appears feasible as designed")
        
        return recommendations
    
    def extract_requirements(self, protocol: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Extract requirements list for Agent 3.
        
        Args:
            protocol: The generated protocol
            
        Returns:
            List of requirements for experiment builder
        """
        requirements = []
        
        # Extract from required resources
        resources = protocol.get('required_resources', {})
        for category, items in resources.items():
            for item in items:
                requirements.append({
                    'requirement_id': str(uuid.uuid4()),
                    'category': category,
                    'item': item,
                    'priority': 'high' if category in ['tools', 'software'] else 'medium',
                    'protocol_id': protocol['protocol_id']
                })
        
        # Extract from validation steps
        for step in protocol.get('validation_steps', []):
            for tool in step.get('required_tools', []):
                requirements.append({
                    'requirement_id': str(uuid.uuid4()),
                    'category': 'validation_tool',
                    'item': tool,
                    'priority': step.get('priority', 'medium'),
                    'protocol_id': protocol['protocol_id'],
                    'step_id': step.get('step_id')
                })
        
        # Add data requirements
        for step in protocol.get('validation_steps', []):
            data_type = step.get('data_collection', {}).get('type')
            if data_type:
                requirements.append({
                    'requirement_id': str(uuid.uuid4()),
                    'category': 'data',
                    'item': data_type,
                    'priority': 'high',
                    'protocol_id': protocol['protocol_id'],
                    'step_id': step.get('step_id')
                })
        
        logger.info(f"Extracted {len(requirements)} requirements from protocol")
        return requirements
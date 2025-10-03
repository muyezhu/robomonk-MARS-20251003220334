"""
Hypothesis Decomposer Module
Breaks down hypotheses into testable key premises
"""
import logging
from typing import Dict, List, Any
import re

logger = logging.getLogger(__name__)


class HypothesisDecomposer:
    """
    Decomposes a hypothesis statement and its components into key premises
    that need to be tested experimentally.
    """
    
    def __init__(self):
        self.decomposition_strategies = {
            'causal': self._decompose_causal,
            'correlational': self._decompose_correlational,
            'comparative': self._decompose_comparative
        }
    
    def decompose_hypothesis(
        self, 
        statement: str, 
        variables: Dict[str, List[str]], 
        assumptions: List[str]
    ) -> List[Dict[str, Any]]:
        """
        Main method to decompose a hypothesis into key premises.
        
        Args:
            statement: The full hypothesis statement
            variables: Dictionary containing independent and dependent variables
            assumptions: List of core assumptions
            
        Returns:
            List of key premises that need to be tested
        """
        logger.info("Starting hypothesis decomposition...")
        
        # Determine hypothesis type
        hypothesis_type = self._classify_hypothesis(statement)
        logger.info(f"Hypothesis classified as: {hypothesis_type}")
        
        # Initialize premises list
        key_premises = []
        
        # Extract premises from the statement structure
        statement_premises = self._extract_statement_premises(
            statement, 
            hypothesis_type,
            variables
        )
        key_premises.extend(statement_premises)
        
        # Create premises for each assumption
        assumption_premises = self._create_assumption_premises(assumptions)
        key_premises.extend(assumption_premises)
        
        # Create premises for variable relationships
        variable_premises = self._create_variable_premises(variables)
        key_premises.extend(variable_premises)
        
        # Add measurement validity premises
        measurement_premises = self._create_measurement_premises(variables)
        key_premises.extend(measurement_premises)
        
        # Assign priority levels
        key_premises = self._prioritize_premises(key_premises)
        
        logger.info(f"Decomposed hypothesis into {len(key_premises)} key premises")
        return key_premises
    
    def _classify_hypothesis(self, statement: str) -> str:
        """
        Classify the hypothesis type based on the statement structure.
        
        Args:
            statement: The hypothesis statement
            
        Returns:
            Type of hypothesis (causal, correlational, comparative)
        """
        statement_lower = statement.lower()
        
        # Check for causal indicators
        causal_indicators = ['if', 'then', 'cause', 'lead to', 'result in', 'because']
        if any(indicator in statement_lower for indicator in causal_indicators):
            return 'causal'
        
        # Check for comparative indicators
        comparative_indicators = ['more than', 'less than', 'greater', 'higher', 'lower', 'compared to']
        if any(indicator in statement_lower for indicator in comparative_indicators):
            return 'comparative'
        
        # Default to correlational
        return 'correlational'
    
    def _extract_statement_premises(
        self, 
        statement: str, 
        hypothesis_type: str,
        variables: Dict[str, List[str]]
    ) -> List[Dict[str, Any]]:
        """
        Extract premises from the hypothesis statement structure.
        
        Args:
            statement: The hypothesis statement
            hypothesis_type: Type of hypothesis
            variables: Variable dictionary
            
        Returns:
            List of premises extracted from the statement
        """
        premises = []
        
        # Use the appropriate decomposition strategy
        if hypothesis_type in self.decomposition_strategies:
            premises = self.decomposition_strategies[hypothesis_type](statement, variables)
        else:
            # Default decomposition
            premises = self._decompose_default(statement, variables)
        
        return premises
    
    def _decompose_causal(self, statement: str, variables: Dict[str, List[str]]) -> List[Dict[str, Any]]:
        """
        Decompose a causal hypothesis.
        
        Args:
            statement: The hypothesis statement
            variables: Variable dictionary
            
        Returns:
            List of causal premises
        """
        premises = []
        
        # Extract the if-then structure
        if_then_pattern = r"[Ii]f\s+(.*?),?\s+then\s+(.*?)(?:,\s+because\s+(.*))?\.?"
        match = re.search(if_then_pattern, statement)
        
        if match:
            condition = match.group(1)
            outcome = match.group(2)
            reason = match.group(3) if match.group(3) else ""
            
            # Premise 1: The condition can be manipulated
            premises.append({
                'premise_id': 'P1',
                'type': 'manipulation_feasibility',
                'description': f"The condition '{condition}' can be systematically manipulated",
                'testable': True,
                'priority': 'high'
            })
            
            # Premise 2: The outcome can be measured
            premises.append({
                'premise_id': 'P2',
                'type': 'measurement_feasibility',
                'description': f"The outcome '{outcome}' can be reliably measured",
                'testable': True,
                'priority': 'high'
            })
            
            # Premise 3: Causal relationship exists
            premises.append({
                'premise_id': 'P3',
                'type': 'causal_relationship',
                'description': f"A causal relationship exists between '{condition}' and '{outcome}'",
                'testable': True,
                'priority': 'critical'
            })
            
            if reason:
                # Premise 4: The mechanism is valid
                premises.append({
                    'premise_id': 'P4',
                    'type': 'mechanism_validity',
                    'description': f"The proposed mechanism '{reason}' is valid",
                    'testable': True,
                    'priority': 'high'
                })
        
        return premises
    
    def _decompose_correlational(self, statement: str, variables: Dict[str, List[str]]) -> List[Dict[str, Any]]:
        """
        Decompose a correlational hypothesis.
        
        Args:
            statement: The hypothesis statement
            variables: Variable dictionary
            
        Returns:
            List of correlational premises
        """
        premises = []
        
        # Extract variables from the statement
        ind_vars = variables.get('independent', [])
        dep_vars = variables.get('dependent', [])
        
        # Premise 1: Variables can be measured
        for var in ind_vars + dep_vars:
            premises.append({
                'premise_id': f'P{len(premises)+1}',
                'type': 'measurement_feasibility',
                'description': f"The variable '{var}' can be accurately measured",
                'testable': True,
                'priority': 'high'
            })
        
        # Premise 2: Correlation exists
        if ind_vars and dep_vars:
            premises.append({
                'premise_id': f'P{len(premises)+1}',
                'type': 'correlation_existence',
                'description': f"A correlation exists between {ind_vars} and {dep_vars}",
                'testable': True,
                'priority': 'critical'
            })
        
        return premises
    
    def _decompose_comparative(self, statement: str, variables: Dict[str, List[str]]) -> List[Dict[str, Any]]:
        """
        Decompose a comparative hypothesis.
        
        Args:
            statement: The hypothesis statement
            variables: Variable dictionary
            
        Returns:
            List of comparative premises
        """
        premises = []
        
        # Extract comparison groups or conditions
        ind_vars = variables.get('independent', [])
        dep_vars = variables.get('dependent', [])
        
        # Premise 1: Groups can be defined
        if ind_vars:
            premises.append({
                'premise_id': 'P1',
                'type': 'group_definition',
                'description': f"Distinct groups can be defined based on {ind_vars}",
                'testable': True,
                'priority': 'high'
            })
        
        # Premise 2: Outcomes can be compared
        if dep_vars:
            premises.append({
                'premise_id': 'P2',
                'type': 'comparison_feasibility',
                'description': f"Outcomes {dep_vars} can be compared across groups",
                'testable': True,
                'priority': 'high'
            })
        
        # Premise 3: Significant difference exists
        premises.append({
            'premise_id': 'P3',
            'type': 'difference_significance',
            'description': "A statistically significant difference exists between groups",
            'testable': True,
            'priority': 'critical'
        })
        
        return premises
    
    def _decompose_default(self, statement: str, variables: Dict[str, List[str]]) -> List[Dict[str, Any]]:
        """
        Default decomposition for unclassified hypotheses.
        
        Args:
            statement: The hypothesis statement
            variables: Variable dictionary
            
        Returns:
            List of default premises
        """
        premises = []
        
        # Create basic premises for all variables
        all_vars = variables.get('independent', []) + variables.get('dependent', [])
        for i, var in enumerate(all_vars, 1):
            premises.append({
                'premise_id': f'P{i}',
                'type': 'variable_validity',
                'description': f"The variable '{var}' is relevant and measurable",
                'testable': True,
                'priority': 'medium'
            })
        
        return premises
    
    def _create_assumption_premises(self, assumptions: List[str]) -> List[Dict[str, Any]]:
        """
        Create premises from the core assumptions.
        
        Args:
            assumptions: List of core assumptions
            
        Returns:
            List of assumption-based premises
        """
        premises = []
        
        for i, assumption in enumerate(assumptions, 1):
            premises.append({
                'premise_id': f'A{i}',
                'type': 'assumption_validity',
                'description': f"Assumption is valid: {assumption}",
                'testable': True,
                'priority': 'high',
                'source': 'core_assumption'
            })
        
        return premises
    
    def _create_variable_premises(self, variables: Dict[str, List[str]]) -> List[Dict[str, Any]]:
        """
        Create premises about variable relationships.
        
        Args:
            variables: Variable dictionary
            
        Returns:
            List of variable relationship premises
        """
        premises = []
        
        ind_vars = variables.get('independent', [])
        dep_vars = variables.get('dependent', [])
        
        # Independence of independent variables
        if len(ind_vars) > 1:
            premises.append({
                'premise_id': f'V1',
                'type': 'variable_independence',
                'description': f"Independent variables {ind_vars} are not confounded",
                'testable': True,
                'priority': 'medium'
            })
        
        # Sensitivity of dependent variables
        for i, dep_var in enumerate(dep_vars, 1):
            premises.append({
                'premise_id': f'V{i+1}',
                'type': 'variable_sensitivity',
                'description': f"Dependent variable '{dep_var}' is sensitive to changes",
                'testable': True,
                'priority': 'medium'
            })
        
        return premises
    
    def _create_measurement_premises(self, variables: Dict[str, List[str]]) -> List[Dict[str, Any]]:
        """
        Create premises about measurement validity and reliability.
        
        Args:
            variables: Variable dictionary
            
        Returns:
            List of measurement-related premises
        """
        premises = []
        
        all_vars = variables.get('independent', []) + variables.get('dependent', [])
        
        for i, var in enumerate(all_vars, 1):
            # Measurement validity
            premises.append({
                'premise_id': f'M{i}a',
                'type': 'measurement_validity',
                'description': f"Measurement of '{var}' is valid (measures what it claims)",
                'testable': True,
                'priority': 'medium'
            })
            
            # Measurement reliability
            premises.append({
                'premise_id': f'M{i}b',
                'type': 'measurement_reliability',
                'description': f"Measurement of '{var}' is reliable (consistent results)",
                'testable': True,
                'priority': 'medium'
            })
        
        return premises
    
    def _prioritize_premises(self, premises: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Assign priority levels to premises based on their importance.
        
        Args:
            premises: List of premises
            
        Returns:
            List of premises with updated priorities
        """
        # Priority order
        priority_order = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
        
        # Sort premises by priority
        premises.sort(key=lambda x: priority_order.get(x.get('priority', 'low'), 3))
        
        # Add testing order
        for i, premise in enumerate(premises, 1):
            premise['testing_order'] = i
        
        return premises
"""
Reusable C++ Template Generator - Metadata-Driven
Generates Monaco Editor templates for ANY problem using metadata
Works for BOTH Practice and Battle modes

This is the SINGLE SOURCE OF TRUTH for C++ template generation
"""

from typing import Dict, List, Any


def generate_cpp_template(problem_metadata: Dict[str, Any]) -> str:
    """
    Generate C++ template code for Monaco Editor from problem metadata
    
    Args:
        problem_metadata: Dictionary containing:
            - functionName: Name of the function (e.g., 'twoSum')
            - className: Name of the class (default: 'Solution')
            - returnType: C++ return type (e.g., 'vector<int>')
            - parameters: List of parameter dicts with 'name' and 'type'
    
    Returns:
        Complete C++ template string with editable user region
    
    Example metadata:
    {
        "functionName": "twoSum",
        "className": "Solution",
        "returnType": "vector<int>",
        "parameters": [
            {"name": "nums", "type": "vector<int>&"},
            {"name": "target", "type": "int"}
        ]
    }
    
    Generated template:
    ```cpp
    #include <vector>
    using namespace std;
    
    class Solution {
    public:
        vector<int> twoSum(vector<int>& nums, int target) {
            // USER CODE START
            // Write your solution here
            
            // USER CODE END
        }
    };
    ```
    """
    # Extract metadata with defaults
    function_name = problem_metadata.get("functionName", "solve")
    class_name = problem_metadata.get("className", "Solution")
    return_type = problem_metadata.get("returnType", "int")
    parameters = problem_metadata.get("parameters", [])
    
    # Build parameter list for function signature
    param_list = ", ".join([f"{p['type']} {p['name']}" for p in parameters])
    
    # Determine required headers based on types
    headers = _determine_required_headers(return_type, parameters)
    headers_code = "\n".join([f"#include {header}" for header in headers])
    
    # Generate the complete template
    template = f"""{headers_code}
using namespace std;

class {class_name} {{
public:
    {return_type} {function_name}({param_list}) {{
        // USER CODE START
        // Write your solution here
        
        // USER CODE END
    }}
}};"""
    
    return template


def _determine_required_headers(return_type: str, parameters: List[Dict[str, str]]) -> List[str]:
    """
    Determine which C++ headers are needed based on types used
    
    Args:
        return_type: Function return type
        parameters: List of parameter dictionaries
    
    Returns:
        List of header strings (e.g., ['<vector>', '<string>'])
    """
    headers = set()
    
    # Collect all types to analyze
    all_types = [return_type] + [p['type'] for p in parameters]
    
    for type_str in all_types:
        type_lower = type_str.lower()
        
        if 'vector' in type_lower:
            headers.add('<vector>')
        if 'string' in type_lower:
            headers.add('<string>')
        if 'map' in type_lower or 'unordered_map' in type_lower:
            headers.add('<unordered_map>')
        if 'set' in type_lower or 'unordered_set' in type_lower:
            headers.add('<unordered_set>')
        if 'stack' in type_lower:
            headers.add('<stack>')
        if 'queue' in type_lower or 'priority_queue' in type_lower:
            headers.add('<queue>')
        if 'list' in type_lower:
            headers.add('<list>')
        if 'pair' in type_lower:
            headers.add('<utility>')
    
    # Always include iostream for basic I/O (used by wrapper)
    headers.add('<iostream>')
    
    # Sort for consistency
    return sorted(list(headers))


def validate_problem_metadata(problem_metadata: Dict[str, Any]) -> tuple[bool, str]:
    """
    Validate that problem metadata has all required fields for template generation
    
    Args:
        problem_metadata: Problem metadata dictionary
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ["functionName", "returnType", "parameters"]
    
    for field in required_fields:
        if field not in problem_metadata:
            return False, f"Missing required field: {field}"
    
    # Validate parameters structure
    parameters = problem_metadata.get("parameters", [])
    if not isinstance(parameters, list):
        return False, "parameters must be a list"
    
    for i, param in enumerate(parameters):
        if not isinstance(param, dict):
            return False, f"Parameter {i} must be a dictionary"
        if "name" not in param or "type" not in param:
            return False, f"Parameter {i} missing 'name' or 'type'"
    
    return True, ""


# Example usage and testing
if __name__ == "__main__":
    # Test with Two Sum problem
    two_sum_metadata = {
        "functionName": "twoSum",
        "className": "Solution",
        "returnType": "vector<int>",
        "parameters": [
            {"name": "nums", "type": "vector<int>&"},
            {"name": "target", "type": "int"}
        ]
    }
    
    print("=" * 80)
    print("Two Sum Template:")
    print("=" * 80)
    print(generate_cpp_template(two_sum_metadata))
    print()
    
    # Test with Valid Parentheses problem
    valid_parens_metadata = {
        "functionName": "isValid",
        "className": "Solution",
        "returnType": "bool",
        "parameters": [
            {"name": "s", "type": "string"}
        ]
    }
    
    print("=" * 80)
    print("Valid Parentheses Template:")
    print("=" * 80)
    print(generate_cpp_template(valid_parens_metadata))
    print()
    
    # Test with Climbing Stairs problem
    climbing_stairs_metadata = {
        "functionName": "climbStairs",
        "className": "Solution",
        "returnType": "int",
        "parameters": [
            {"name": "n", "type": "int"}
        ]
    }
    
    print("=" * 80)
    print("Climbing Stairs Template:")
    print("=" * 80)
    print(generate_cpp_template(climbing_stairs_metadata))

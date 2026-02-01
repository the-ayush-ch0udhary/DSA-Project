"""
Update all existing problems with C++ metadata for template generation
This enables metadata-driven template generation for ANY problem
"""

from database import problems_collection

# Metadata for all problems
# Each problem gets: functionName, className, returnType, parameters, inputFormat, outputFormat
problems_metadata = [
    {
        "problem_id": "two-sum",
        "metadata": {
            "functionName": "twoSum",
            "className": "Solution",
            "returnType": "vector<int>",
            "parameters": [
                {"name": "nums", "type": "vector<int>&"},
                {"name": "target", "type": "int"}
            ],
            "inputFormat": ["array_int", "int"],
            "outputFormat": "array_int"
        }
    },
    {
        "problem_id": "reverse-string",
        "metadata": {
            "functionName": "reverseString",
            "className": "Solution",
            "returnType": "void",
            "parameters": [
                {"name": "s", "type": "vector<char>&"}
            ],
            "inputFormat": ["array_string"],
            "outputFormat": "array_string"
        }
    },
    {
        "problem_id": "valid-parentheses",
        "metadata": {
            "functionName": "isValid",
            "className": "Solution",
            "returnType": "bool",
            "parameters": [
                {"name": "s", "type": "string"}
            ],
            "inputFormat": ["string"],
            "outputFormat": "bool"
        }
    },
    {
        "problem_id": "merge-sorted-arrays",
        "metadata": {
            "functionName": "merge",
            "className": "Solution",
            "returnType": "void",
            "parameters": [
                {"name": "nums1", "type": "vector<int>&"},
                {"name": "m", "type": "int"},
                {"name": "nums2", "type": "vector<int>&"},
                {"name": "n", "type": "int"}
            ],
            "inputFormat": ["array_int", "int", "array_int", "int"],
            "outputFormat": "array_int"
        }
    },
    {
        "problem_id": "maximum-subarray",
        "metadata": {
            "functionName": "maxSubArray",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "nums", "type": "vector<int>&"}
            ],
            "inputFormat": ["array_int"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "longest-substring",
        "metadata": {
            "functionName": "lengthOfLongestSubstring",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "s", "type": "string"}
            ],
            "inputFormat": ["string"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "container-with-most-water",
        "metadata": {
            "functionName": "maxArea",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "height", "type": "vector<int>&"}
            ],
            "inputFormat": ["array_int"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "reverse-linked-list",
        "metadata": {
            "functionName": "reverseList",
            "className": "Solution",
            "returnType": "ListNode*",
            "parameters": [
                {"name": "head", "type": "ListNode*"}
            ],
            "inputFormat": ["array_int"],
            "outputFormat": "array_int"
        }
    },
    {
        "problem_id": "linked-list-cycle",
        "metadata": {
            "functionName": "hasCycle",
            "className": "Solution",
            "returnType": "bool",
            "parameters": [
                {"name": "head", "type": "ListNode*"}
            ],
            "inputFormat": ["array_int", "int"],
            "outputFormat": "bool"
        }
    },
    {
        "problem_id": "binary-tree-inorder",
        "metadata": {
            "functionName": "inorderTraversal",
            "className": "Solution",
            "returnType": "vector<int>",
            "parameters": [
                {"name": "root", "type": "TreeNode*"}
            ],
            "inputFormat": ["array_int"],
            "outputFormat": "array_int"
        }
    },
    {
        "problem_id": "climbing-stairs",
        "metadata": {
            "functionName": "climbStairs",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "n", "type": "int"}
            ],
            "inputFormat": ["int"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "house-robber",
        "metadata": {
            "functionName": "rob",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "nums", "type": "vector<int>&"}
            ],
            "inputFormat": ["array_int"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "coin-change",
        "metadata": {
            "functionName": "coinChange",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "coins", "type": "vector<int>&"},
                {"name": "amount", "type": "int"}
            ],
            "inputFormat": ["array_int", "int"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "palindrome-number",
        "metadata": {
            "functionName": "isPalindrome",
            "className": "Solution",
            "returnType": "bool",
            "parameters": [
                {"name": "x", "type": "int"}
            ],
            "inputFormat": ["int"],
            "outputFormat": "bool"
        }
    },
    {
        "problem_id": "fizz-buzz",
        "metadata": {
            "functionName": "fizzBuzz",
            "className": "Solution",
            "returnType": "vector<string>",
            "parameters": [
                {"name": "n", "type": "int"}
            ],
            "inputFormat": ["int"],
            "outputFormat": "array_string"
        }
    },
    {
        "problem_id": "number-of-islands",
        "metadata": {
            "functionName": "numIslands",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "grid", "type": "vector<vector<char>>&"}
            ],
            "inputFormat": ["array_string"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "course-schedule",
        "metadata": {
            "functionName": "canFinish",
            "className": "Solution",
            "returnType": "bool",
            "parameters": [
                {"name": "numCourses", "type": "int"},
                {"name": "prerequisites", "type": "vector<vector<int>>&"}
            ],
            "inputFormat": ["int", "array_int"],
            "outputFormat": "bool"
        }
    },
    {
        "problem_id": "search-rotated-array",
        "metadata": {
            "functionName": "search",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "nums", "type": "vector<int>&"},
                {"name": "target", "type": "int"}
            ],
            "inputFormat": ["array_int", "int"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "word-ladder",
        "metadata": {
            "functionName": "ladderLength",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "beginWord", "type": "string"},
                {"name": "endWord", "type": "string"},
                {"name": "wordList", "type": "vector<string>&"}
            ],
            "inputFormat": ["string", "string", "array_string"],
            "outputFormat": "int"
        }
    },
    {
        "problem_id": "trapping-rain-water",
        "metadata": {
            "functionName": "trap",
            "className": "Solution",
            "returnType": "int",
            "parameters": [
                {"name": "height", "type": "vector<int>&"}
            ],
            "inputFormat": ["array_int"],
            "outputFormat": "int"
        }
    }
]


def update_all_problem_metadata():
    """
    Update all problems in database with C++ metadata
    This enables metadata-driven template generation
    """
    updated_count = 0
    not_found_count = 0
    
    print("🚀 Updating problem metadata for C++ template generation...\n")
    
    for problem_data in problems_metadata:
        problem_id = problem_data["problem_id"]
        metadata = problem_data["metadata"]
        
        # Update problem with metadata
        result = problems_collection.update_one(
            {"problem_id": problem_id},
            {"$set": {"metadata": metadata}}
        )
        
        if result.matched_count > 0:
            updated_count += 1
            print(f"✓ Updated metadata for: {problem_id}")
        else:
            not_found_count += 1
            print(f"⚠ Problem not found: {problem_id}")
    
    print(f"\n{'=' * 80}")
    print(f"✅ Successfully updated {updated_count} problems with metadata")
    if not_found_count > 0:
        print(f"⚠ {not_found_count} problems not found in database")
    print(f"{'=' * 80}\n")
    
    # Verify metadata structure
    print("🔍 Verifying metadata structure...\n")
    sample_problem = problems_collection.find_one({"problem_id": "two-sum"})
    if sample_problem and "metadata" in sample_problem:
        print("Sample metadata (two-sum):")
        print(f"  Function: {sample_problem['metadata']['functionName']}")
        print(f"  Return Type: {sample_problem['metadata']['returnType']}")
        print(f"  Parameters: {len(sample_problem['metadata']['parameters'])} params")
        print(f"  Input Format: {sample_problem['metadata']['inputFormat']}")
        print(f"  Output Format: {sample_problem['metadata']['outputFormat']}")
        print("\n✅ Metadata structure verified!")
    else:
        print("❌ Could not verify metadata structure")
    
    return updated_count


if __name__ == "__main__":
    update_all_problem_metadata()

"""
End-to-End Test for C++ Template Generation System
Tests the complete flow from database to API to template generation
"""

import requests
import json
from database import problems_collection

API_BASE_URL = "http://localhost:8001"

def test_template_endpoint():
    """Test that template endpoint works for various problems"""
    print("=" * 80)
    print("🧪 Testing C++ Template Generation System")
    print("=" * 80)
    print()
    
    # Get list of problems to test
    test_problems = [
        "two-sum",
        "valid-parentheses",
        "climbing-stairs",
        "coin-change",
        "maximum-subarray"
    ]
    
    all_passed = True
    
    for problem_id in test_problems:
        print(f"\n📝 Testing: {problem_id}")
        print("-" * 80)
        
        try:
            # Test 1: Check metadata exists in database
            problem = problems_collection.find_one({"problem_id": problem_id})
            if not problem:
                print(f"❌ Problem not found in database: {problem_id}")
                all_passed = False
                continue
            
            if "metadata" not in problem:
                print(f"❌ Metadata missing for problem: {problem_id}")
                all_passed = False
                continue
            
            metadata = problem["metadata"]
            print(f"✅ Database metadata exists")
            print(f"   Function: {metadata['functionName']}")
            print(f"   Return Type: {metadata['returnType']}")
            print(f"   Parameters: {len(metadata['parameters'])}")
            
            # Test 2: Call template API endpoint
            response = requests.get(f"{API_BASE_URL}/api/problems/{problem_id}/template")
            
            if response.status_code != 200:
                print(f"❌ API returned status {response.status_code}")
                print(f"   Error: {response.text}")
                all_passed = False
                continue
            
            data = response.json()
            
            if not data.get("success"):
                print(f"❌ API returned success=false")
                all_passed = False
                continue
            
            print(f"✅ API endpoint working")
            
            # Test 3: Validate template structure
            template = data.get("template", "")
            
            if not template:
                print(f"❌ Template is empty")
                all_passed = False
                continue
            
            # Check required components
            checks = [
                ("#include" in template, "Contains #include statements"),
                ("using namespace std;" in template, "Contains using namespace"),
                ("class Solution" in template, "Contains Solution class"),
                ("// USER CODE START" in template, "Contains USER CODE START marker"),
                ("// USER CODE END" in template, "Contains USER CODE END marker"),
                (metadata["functionName"] in template, f"Contains function {metadata['functionName']}"),
            ]
            
            template_valid = True
            for check, description in checks:
                if check:
                    print(f"   ✓ {description}")
                else:
                    print(f"   ✗ {description}")
                    template_valid = False
            
            if template_valid:
                print(f"✅ Template structure valid")
            else:
                print(f"❌ Template structure invalid")
                all_passed = False
            
            # Display sample template
            print(f"\n📄 Generated Template:")
            print("-" * 80)
            print(template[:300] + "..." if len(template) > 300 else template)
            print("-" * 80)
            
        except Exception as e:
            print(f"❌ Exception occurred: {str(e)}")
            all_passed = False
    
    print("\n" + "=" * 80)
    if all_passed:
        print("✅ ALL TESTS PASSED!")
        print("🎉 C++ Template Generation System is working correctly!")
    else:
        print("❌ SOME TESTS FAILED")
        print("⚠️  Please check the errors above")
    print("=" * 80)
    print()
    
    return all_passed


def test_metadata_coverage():
    """Test that all problems have metadata"""
    print("\n" + "=" * 80)
    print("📊 Checking Metadata Coverage")
    print("=" * 80)
    print()
    
    all_problems = list(problems_collection.find({}))
    total_problems = len(all_problems)
    problems_with_metadata = sum(1 for p in all_problems if "metadata" in p)
    
    print(f"Total problems: {total_problems}")
    print(f"Problems with metadata: {problems_with_metadata}")
    print(f"Coverage: {problems_with_metadata / total_problems * 100:.1f}%")
    
    if problems_with_metadata == total_problems:
        print("✅ All problems have metadata!")
    else:
        print("⚠️  Some problems are missing metadata:")
        for problem in all_problems:
            if "metadata" not in problem:
                print(f"   - {problem['problem_id']}")
    
    print()


def test_wrapper_compatibility():
    """Test that templates are compatible with wrapper generator"""
    print("\n" + "=" * 80)
    print("🔗 Testing Wrapper Compatibility")
    print("=" * 80)
    print()
    
    from code_wrapper import generate_wrapper
    
    # Test with Two Sum
    problem = problems_collection.find_one({"problem_id": "two-sum"})
    metadata = problem["metadata"]
    
    # Sample user code
    user_code = """vector<int> result;
result.push_back(0);
result.push_back(1);
return result;"""
    
    print("Testing wrapper generation with metadata...")
    
    try:
        result = generate_wrapper(
            user_code=user_code,
            problem_metadata=metadata,
            language="cpp"
        )
        
        if result["success"]:
            print("✅ Wrapper generation successful")
            wrapped_code = result["wrappedCode"]
            print(f"   Wrapped code length: {len(wrapped_code)} characters")
            print(f"   Contains main(): {'int main()' in wrapped_code}")
            print(f"   Contains user code: {user_code[:20] in wrapped_code}")
        else:
            print(f"❌ Wrapper generation failed: {result['error']}")
    
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
    
    print()


if __name__ == "__main__":
    # Run all tests
    test_metadata_coverage()
    test_passed = test_template_endpoint()
    test_wrapper_compatibility()
    
    # Exit with appropriate code
    exit(0 if test_passed else 1)

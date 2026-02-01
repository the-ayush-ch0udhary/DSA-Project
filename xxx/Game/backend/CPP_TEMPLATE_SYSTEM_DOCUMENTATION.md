# C++ Template Generation System - Complete Documentation

## 🎯 Overview

This document describes the **metadata-driven C++ template generation system** that provides a single, reusable solution for generating C++ code templates for **any problem** in both **Practice Mode** and **Battle Mode**.

## ✅ Key Features

- **Metadata-Driven**: Templates generated automatically from problem metadata
- **Mode-Agnostic**: Works seamlessly for both Practice and Battle modes
- **Future-Proof**: New problems only require metadata - no code changes
- **No Hardcoding**: Eliminates all hardcoded function signatures
- **Consistent**: Single source of truth for template generation
- **Scalable**: Easy to extend for new problems

---

## 🏗️ System Architecture

### Data Flow

```
┌──────────────────────────────────────────────────────────────────┐
│                      Problem Metadata (Database)                  │
│  {                                                                │
│    "functionName": "twoSum",                                      │
│    "className": "Solution",                                       │
│    "returnType": "vector<int>",                                   │
│    "parameters": [                                                │
│      {"name": "nums", "type": "vector<int>&"},                    │
│      {"name": "target", "type": "int"}                            │
│    ],                                                             │
│    "inputFormat": ["array_int", "int"],                           │
│    "outputFormat": "array_int"                                    │
│  }                                                                │
└──────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────┐
│              Backend: cpp_template_generator.py                   │
│                                                                   │
│  def generate_cpp_template(metadata):                             │
│    → Reads metadata                                               │
│    → Determines required headers                                  │
│    → Builds function signature                                    │
│    → Creates complete C++ template                                │
│    → Returns template with USER CODE region                       │
└──────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────┐
│        API Endpoint: GET /api/problems/{id}/template              │
│                                                                   │
│  {                                                                │
│    "success": true,                                               │
│    "template": "#include <vector>...",                            │
│    "problemId": "two-sum",                                        │
│    "metadata": {...}                                              │
│  }                                                                │
└──────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────┐
│                Frontend: Practice & Battle Pages                  │
│                                                                   │
│  → Fetch template from API                                        │
│  → Load into Monaco Editor                                        │
│  → User writes code in editable region                            │
│  → Extract user code for submission                               │
└──────────────────────────────────────────────────────────────────┘
```

---

## 📁 Key Files

### Backend

#### 1. **`cpp_template_generator.py`** (NEW)
- **Purpose**: Core template generation utility
- **Location**: `/app/backend/cpp_template_generator.py`
- **Key Function**: `generate_cpp_template(problem_metadata)`
- **Features**:
  - Metadata-driven template generation
  - Automatic header detection
  - Consistent formatting
  - Validation support

#### 2. **`update_problem_metadata.py`** (NEW)
- **Purpose**: Populate database with problem metadata
- **Location**: `/app/backend/update_problem_metadata.py`
- **Usage**: Run once to add metadata to all problems
- **Command**: `python update_problem_metadata.py`

#### 3. **`server.py`** (UPDATED)
- **New Endpoint**: `GET /api/problems/{problem_id}/template`
- **Purpose**: Serve C++ templates dynamically
- **Returns**: Template + metadata for any problem

### Frontend

#### 1. **`CodeEditor.tsx`** (UPDATED)
- **Removed**: Hardcoded `createCppTemplate()` function
- **Location**: `/app/frontend/src/components/CodeEditor.tsx`
- **Change**: Now relies on backend API for templates

#### 2. **Practice Page** (UPDATED)
- **File**: `/app/frontend/src/app/(app)/practice/[problemId]/page.tsx`
- **Change**: Fetches template from `/api/problems/{id}/template`
- **No Hardcoding**: Dynamically loads correct template for any problem

#### 3. **Battle Page** (UPDATED)
- **File**: `/app/frontend/src/app/(app)/battle/[matchId]/page.tsx`
- **Change**: Fetches template from `/api/problems/{id}/template`
- **No Hardcoding**: Dynamically loads correct template for any problem

---

## 📊 Problem Metadata Structure

Every problem in the database now has a `metadata` field:

```json
{
  "problem_id": "two-sum",
  "title": "Two Sum",
  "description": "...",
  "difficulty": "Easy",
  "category": "Arrays",
  "metadata": {
    "functionName": "twoSum",
    "className": "Solution",
    "returnType": "vector<int>",
    "parameters": [
      {
        "name": "nums",
        "type": "vector<int>&"
      },
      {
        "name": "target",
        "type": "int"
      }
    ],
    "inputFormat": ["array_int", "int"],
    "outputFormat": "array_int"
  }
}
```

### Metadata Fields

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `functionName` | string | Name of the C++ function | `"twoSum"` |
| `className` | string | Name of the solution class | `"Solution"` |
| `returnType` | string | C++ return type | `"vector<int>"` |
| `parameters` | array | List of parameter objects | `[{"name": "nums", "type": "vector<int>&"}]` |
| `inputFormat` | array | Input parsing formats | `["array_int", "int"]` |
| `outputFormat` | string | Output formatting type | `"array_int"` |

---

## 🔄 Template Generation Process

### Step 1: Frontend Requests Template

```typescript
// Practice or Battle page
const API_URL = getApiUrl();
const response = await fetch(`${API_URL}/api/problems/${problemId}/template`);
const data = await response.json();
const template = data.template;
```

### Step 2: Backend Retrieves Metadata

```python
# server.py
problem = problems_collection.find_one({"problem_id": problem_id})
problem_metadata = problem.get("metadata")
```

### Step 3: Template Generator Creates Template

```python
# cpp_template_generator.py
template = generate_cpp_template(problem_metadata)
```

### Step 4: Template Returned to Frontend

```json
{
  "success": true,
  "template": "#include <iostream>\n#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    vector<int> twoSum(vector<int>& nums, int target) {\n        // USER CODE START\n        // Write your solution here\n        \n        // USER CODE END\n    }\n};",
  "problemId": "two-sum",
  "problemTitle": "Two Sum",
  "metadata": {...}
}
```

### Step 5: Monaco Editor Loads Template

```typescript
// CodeEditor component
setDefaultCode(template);
setCode(template);
```

---

## 🆕 Adding a New Problem

To add a new problem to the system, follow these steps:

### 1. Add Problem Data to `seed_problems.py`

```python
{
    "problem_id": "new-problem",
    "title": "New Problem Title",
    "description": "Problem description...",
    "difficulty": "Medium",
    "category": "Arrays",
    "examples": [...],
    "testCases": [...]
}
```

### 2. Add Metadata to `update_problem_metadata.py`

```python
{
    "problem_id": "new-problem",
    "metadata": {
        "functionName": "newProblem",
        "className": "Solution",
        "returnType": "vector<int>",
        "parameters": [
            {"name": "nums", "type": "vector<int>&"}
        ],
        "inputFormat": ["array_int"],
        "outputFormat": "array_int"
    }
}
```

### 3. Run Database Update

```bash
cd /app/backend
python seed_problems.py
python update_problem_metadata.py
```

### 4. Done! ✅

The new problem is now available with:
- ✅ Auto-generated C++ template
- ✅ Works in Practice Mode
- ✅ Works in Battle Mode
- ✅ No frontend code changes needed

---

## 🧪 Testing the System

### Test Backend Template Generation

```bash
# Test template endpoint
curl http://localhost:8001/api/problems/two-sum/template

# Expected response:
{
  "success": true,
  "template": "...",
  "problemId": "two-sum",
  "problemTitle": "Two Sum",
  "metadata": {...}
}
```

### Test Template Generator Directly

```bash
cd /app/backend
python cpp_template_generator.py

# Outputs sample templates for:
# - Two Sum
# - Valid Parentheses
# - Climbing Stairs
```

### Test Different Problems

```bash
# Test various problems
curl http://localhost:8001/api/problems/valid-parentheses/template
curl http://localhost:8001/api/problems/climbing-stairs/template
curl http://localhost:8001/api/problems/coin-change/template
```

---

## 🔍 How Headers are Auto-Detected

The template generator automatically includes the necessary C++ headers based on the types used:

```python
def _determine_required_headers(return_type, parameters):
    headers = set()
    all_types = [return_type] + [p['type'] for p in parameters]
    
    for type_str in all_types:
        if 'vector' in type_lower:
            headers.add('<vector>')
        if 'string' in type_lower:
            headers.add('<string>')
        if 'map' in type_lower:
            headers.add('<unordered_map>')
        # ... etc
    
    return sorted(list(headers))
```

### Example Header Detection

| Types Used | Headers Included |
|------------|------------------|
| `vector<int>`, `int` | `<iostream>`, `<vector>` |
| `string` | `<iostream>`, `<string>` |
| `vector<int>`, `unordered_map<int, int>` | `<iostream>`, `<unordered_map>`, `<vector>` |

---

## 🎨 Template Structure

Every generated template follows this structure:

```cpp
// 1. HEADERS (auto-detected)
#include <iostream>
#include <vector>
using namespace std;

// 2. SOLUTION CLASS
class Solution {
public:
    // 3. FUNCTION SIGNATURE (from metadata)
    vector<int> twoSum(vector<int>& nums, int target) {
        // 4. USER CODE REGION (editable in Monaco)
        // USER CODE START
        // Write your solution here
        
        // USER CODE END
    }
};
```

---

## 🔒 Read-Only Regions

The Monaco Editor enforces that only the region between `// USER CODE START` and `// USER CODE END` is editable:

- **Read-Only**: Headers, class definition, function signature
- **Editable**: Code between the markers
- **Protected**: Users cannot modify the structure

---

## 🚀 Benefits of This System

### Before (Hardcoded)
```typescript
// ❌ Hardcoded function signatures
const template = createCppTemplate(
  'Two Sum',
  'vector<int> twoSum(vector<int>& nums, int target)'
);
```

**Problems:**
- ❌ Every problem needs manual code changes
- ❌ Practice and Battle have separate templates
- ❌ Difficult to maintain
- ❌ Error-prone
- ❌ Not scalable

### After (Metadata-Driven)
```typescript
// ✅ Dynamic template fetching
const response = await fetch(`${API_URL}/api/problems/${id}/template`);
const template = response.json().template;
```

**Benefits:**
- ✅ Single source of truth (metadata)
- ✅ Works for any problem automatically
- ✅ Practice and Battle use same system
- ✅ Easy to maintain
- ✅ Scalable
- ✅ Future-proof

---

## 📋 Integration with Existing Systems

### Wrapper Generation (Unchanged)

The existing wrapper generation system in `code_wrapper.py` **continues to work** without changes:

```python
# code_wrapper.py already uses metadata
result = generate_wrapper(
    user_code=request.userCode,
    problem_metadata=request.problemMetadata,
    language=request.language
)
```

### Judge0 Execution (Unchanged)

The Judge0 execution flow remains the same:
1. Frontend extracts user code
2. Backend generates wrapper using metadata
3. Wrapper is executed on Judge0
4. Results returned to frontend

### Verdict System (Unchanged)

The verdict system continues to work as before - it receives wrapped code and tests against test cases.

---

## 🎯 Summary

### What Changed
- ✅ Added `cpp_template_generator.py` - Core template generator
- ✅ Added `update_problem_metadata.py` - Metadata population script
- ✅ Added `/api/problems/{id}/template` endpoint - Template API
- ✅ Updated Practice page - Dynamic template fetching
- ✅ Updated Battle page - Dynamic template fetching
- ✅ Removed hardcoded `createCppTemplate()` function

### What Stayed the Same
- ✅ Wrapper generation system (`code_wrapper.py`)
- ✅ Judge0 execution flow (`judge0_service.py`)
- ✅ Verdict system (`verdict_service.py`)
- ✅ Monaco Editor component (`CodeEditor.tsx`)
- ✅ Test case system
- ✅ User authentication
- ✅ All existing features

### Result
A **clean, maintainable, scalable** system where:
- **Backend** generates templates from metadata
- **Frontend** fetches templates dynamically
- **New problems** require only metadata
- **No hardcoding** anywhere
- **Single source of truth** for all template generation

---

## 🔧 Maintenance

### To Add a New Problem Type
1. Add metadata to `update_problem_metadata.py`
2. Run: `python update_problem_metadata.py`
3. Done! Template auto-generates

### To Modify Template Format
1. Edit `cpp_template_generator.py`
2. Changes apply to ALL problems automatically
3. No frontend changes needed

### To Support New C++ Types
1. Update `_determine_required_headers()` in `cpp_template_generator.py`
2. Add header detection logic for the new type
3. All templates automatically include correct headers

---

## ✅ Conclusion

This system provides a **production-ready, metadata-driven C++ template generation solution** that:
- Works for any problem
- Supports both Practice and Battle modes
- Requires no code changes for new problems
- Maintains backward compatibility
- Scales effortlessly

**One source of truth. Zero hardcoding. Infinite scalability.**

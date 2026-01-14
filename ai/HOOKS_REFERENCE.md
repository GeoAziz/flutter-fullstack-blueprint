# AI Hooks System Documentation

Complete specification and usage guide for the 9 core validation and quality hooks.

## Overview

Hooks are Python scripts that execute at specific points in the development workflow to enforce quality standards and security policies. They act as automated quality gates preventing bad code from reaching production.

```
User Request
    ↓
[user_prompt_submit.py] - Validates PRD, injects context, activates agents
    ↓
[prd_validator.py] - Ensures PRD is complete and specific
    ↓
Claude Code (Orchestrator) + Agent Execution
    ↓
[pre_tool_use.py] - Validates operations before execution
    ↓
Tool Execution (create_file, edit_file, run_terminal)
    ↓
[post_tool_use.py] - Validates output quality, runs syntax checks
    ↓
[flutter_performance_guard.py] - Enforces performance budgets
[security_scanner.py] - Detects vulnerabilities
[test_enforcer.py] - Verifies test coverage
[golden_test_runner.py] - Visual regression detection
    ↓
[stop_validator.py] - Final merge readiness check
    ↓
Merge to main
```

---

## Hook 1: user_prompt_submit.py

**Executes:** When user submits a request to Claude Code

**Purpose:** Validate requirements and inject context before processing

### Key Functions

```python
validate_prd_exists()        # Check PRD exists and is complete
validate_constraints()       # Verify constraints.md exists  
validate_request()          # Validate user request quality
load_product_context()      # Load all product/ documentation
load_patterns()             # Load successful patterns
load_training_data()        # Load previous execution data
determine_agents()          # Identify required agents
set_execution_constraints() # Define resource limits
inject_context()            # Enhance prompt with context
```

### Example Output

```json
{
  "status": "approved",
  "agents_to_activate": ["orchestrator", "flutter_widget_builder", "test_engineer"],
  "execution_constraints": {
    "max_tokens": 32000,
    "max_time_seconds": 300,
    "quality_gate": true,
    "test_coverage_minimum": 0.80
  },
  "enhanced_prompt": "..."
}
```

### Rejection Scenarios

- PRD doesn't exist
- PRD is missing sections
- Request lacks proper context
- Product constraints not defined

---

## Hook 2: prd_validator.py

**Executes:** Before any implementation starts

**Purpose:** Verify Product Requirements Document completeness

### Validations

```
✓ Required Sections (9)
  - Problem Statement
  - User Personas  
  - Success Metrics
  - Core Features
  - Constraints
  - Non-Goals
  - User Flows
  - Design Requirements
  - Execution Metrics

✓ Problem Statement
  - At least 100 characters
  - Mentions the user
  
✓ User Personas
  - At least 1 persona
  - Contains Goal, Pain Point, Skill Level

✓ Success Metrics
  - All metrics include numbers (not "be fast")
  - At least 2 metrics defined

✓ Core Features
  - Features have P0/P1/P2 priority
  - All features have acceptance criteria

✓ Non-Goals
  - Explicit exclusions
  - Rationale for each exclusion

✓ User Flows
  - References to user_flows.md

✓ Constraints  
  - References to constraints.md
```

### Example Check

```markdown
# Product Requirements

## Problem Statement
Users struggle to manage their daily tasks efficiently... (150 characters ✓)

## Success Metrics
- 80% of users create at least 1 task per day
- Average task completion rate > 70%
- App startup < 2 seconds

## Core Features

### P0 (MVP)
- **Create Task**
  - Acceptance Criteria:
    - User can enter task title (max 100 chars)
    - User can set due date
    - Task persists to local storage
```

### Status Codes

- **approved** - PRD is complete and specific
- **rejected** - PRD has critical gaps

---

## Hook 3: pre_tool_use.py

**Executes:** Before ANY tool is executed (create_file, edit, terminal)

**Purpose:** Prevent dangerous operations and enforce constraints

### Checks

```
✓ Protected Directories
  - Cannot modify product/ folder
  - Cannot delete ai/policies.md
  - Cannot delete core documentation

✓ Allowed Directories
  - mobile/ ✓
  - backend/ ✓
  - infra/ ✓
  - ai/hooks/ ✓
  - ai/agents/ ✓
  
✓ File Content
  - No hardcoded secrets (API keys, passwords)
  - No suspicious patterns
  
✓ Terminal Commands
  - No dangerous commands (rm -rf /)
  - No force push to main
  - No output suppression
  - No production deploys without confirmation

✓ Git Operations
  - No force-with-lease on protected branches
  - Feature branches only

✓ Rate Limiting
  - Max 50 operations per request
```

### Dangerous Patterns Blocked

```python
BLOCKED = [
    "rm -rf /",
    "rm -rf product/",
    "git push --force-with-lease",
    "output suppression",
    "hardcoded passwords",
]
```

### Example Rejection

```json
{
  "status": "blocked",
  "operation_type": "create_file",
  "issues": [
    "Path mobile/lib/main.dart contains hardcoded API key"
  ]
}
```

---

## Hook 4: post_tool_use.py

**Executes:** After tool execution completes

**Purpose:** Verify output quality and run immediate tests

### Checks

```
✓ File Exists
  - Verify file was actually created

✓ Syntax
  - Dart: dart analyze
  - Python: python -m py_compile
  
✓ Formatting
  - No trailing whitespace
  - No tabs
  - Lines < 120 characters
  - Classes documented (///)

✓ Code Patterns
  - Uses final instead of var
  - Proper error handling
  - Type hints in Python
  - Docstrings exist

✓ Test Coverage
  - Tests exist for source files
  - Proper test organization

✓ Import Safety
  - No circular dependencies
  - Relative imports don't go up too many levels

✓ Training Data
  - Update execution metrics
  - Log successful builds
```

### Quality Gates

```
Quality Gate Summary
├── Syntax Check      → MUST pass
├── Formatting        → MUST pass
├── Code Patterns     → MUST pass
├── Tests Exist       → Recommended
└── Training Data     → Always update
```

---

## Hook 5: flutter_performance_guard.py

**Executes:** Before merge

**Purpose:** Enforce performance budgets defined in product/performance_budget.md

### Budgets

```
app_size_mb               ≤ 25 MB
cold_start_seconds        ≤ 3.0 s
warm_start_seconds        ≤ 1.0 s
time_to_interactive       ≤ 2.0 s
fps_minimum              ≥ 60 FPS
memory_mb_maximum        ≤ 150 MB
network_latency_p95_ms   ≤ 500 ms
build_time_seconds       ≤ 300 s (5 min)
```

### Checks

```
✓ App Size
  - Check compiled APK/IPA size

✓ Dependencies
  - Count pubspec.yaml dependencies
  - Flag if > 50 total

✓ Code Metrics
  - Max file size: 500 lines
  - Detect large methods

✓ Startup Time
  - Analyze main.dart initialization
  - Estimate based on patterns

✓ Memory
  - Detect subscription leaks
  - Check for context leaks

✓ Network
  - Verify API calls use caching
  - Check for large payloads
```

### Example Violation

```json
{
  "status": "failed",
  "checks": [
    {
      "name": "app_size",
      "status": "failed",
      "message": "App size 28.5MB exceeds budget 25MB",
      "metrics": {
        "budget_mb": 25,
        "actual_mb": 28.5
      }
    }
  ]
}
```

---

## Hook 6: security_scanner.py

**Executes:** Before merge

**Purpose:** Detect security vulnerabilities

### Scans

```
✓ Secrets Detection
  - API keys
  - Passwords
  - Tokens
  - AWS secrets
  - GitHub tokens

✓ Dangerous Patterns
  - eval() / exec() calls
  - SQL injection patterns
  - Insecure deserialization
  - Unencrypted HTTP

✓ Dart-Specific
  - Insecure random (should use SecureRandom)
  - SQL injection in database calls
  - Missing HTTPS

✓ Python-Specific
  - Using random instead of secrets
  - String formatting in SQL
  - pickle.loads() usage

✓ Dependencies
  - Check for known vulnerable versions
  - Verify package integrity

✓ Communication
  - All external calls use HTTPS
  - No cleartext traffic
```

### Severity Levels

```
Critical  → Must fix before merge
  - Hardcoded secrets
  - Dangerous function calls
  
High      → Should fix before merge
  - Insecure random
  - SQL injection risk
  - Vulnerable dependencies

Medium    → Should review
  - Missing HTTPS
  - Deprecated functions
```

### Example Finding

```json
{
  "status": "failed",
  "findings": {
    "critical": [
      {
        "file": "mobile/lib/services/api.dart",
        "line": 42,
        "type": "API Key",
        "message": "Hardcoded API key detected"
      }
    ]
  }
}
```

---

## Hook 7: test_enforcer.py

**Executes:** Before merge

**Purpose:** Enforce test coverage requirements

### Coverage Requirements

```
Unit Tests          ≥ 80% coverage
Widget Tests        ≥ 60% coverage
Integration Tests   ≥ 40% coverage
Backend Tests       ≥ 80% coverage
```

### Checks

```
✓ Test Files Exist
  - Count by type (unit, widget, integration)
  - Estimate coverage from ratio

✓ Dart Test Quality
  - Descriptive test names (not "test" or "should work")
  - Proper setUp() usage
  - expect() assertions
  - No vague test names

✓ Backend Tests
  - pytest configuration exists
  - Test files in tests/ directory
  - Type hints in tests

✓ Untested Code
  - Find source files without tests
  - Flag high-impact untested code

✓ Coverage Estimation
  - Test file count / Source file count
  - Rough estimate of actual coverage
```

### Example Report

```json
{
  "status": "warning",
  "coverage": {
    "lib_files": 45,
    "test_files": 32,
    "estimated_coverage": 71.1
  },
  "checks": {
    "dart_quality": {
      "passed": true
    },
    "untested_code": {
      "issues": [
        "No tests for services/auth_service.dart",
        "No tests for models/user.dart"
      ]
    }
  }
}
```

---

## Hook 8: golden_test_runner.py

**Executes:** Before merge

**Purpose:** Visual regression detection via golden/screenshot tests

### Functionality

```
✓ Golden Test Setup
  - Verify test/goldens/ exists
  - Check for golden_toolkit dependency
  - Verify golden test files

✓ Image Validation
  - File size checks (10KB - 500KB range)
  - PNG format verification
  - Compression validation

✓ Coverage Estimation
  - Count golden tests vs UI elements
  - Target: Golden tests for key screens

✓ Golden Test Execution
  - Run: flutter test --update-goldens test/goldens
  - Compare against baseline
  - Detect visual changes
```

### Visual Coverage

```
Screens with goldens  / Total screens
Example: 8 / 12 screens = 67% coverage
```

### Example Output

```json
{
  "status": "ready",
  "counts": {
    "test_files": 5,
    "image_files": 8
  },
  "coverage": {
    "screens_found": 12,
    "golden_tests": 8,
    "estimated_coverage": 66.7
  },
  "next_step": "Run 'flutter test --update-goldens test/goldens'"
}
```

---

## Hook 9: stop_validator.py

**Executes:** Final check before merge to main

**Purpose:** Gate merge with comprehensive quality check

### Final Checks

```
Blockers (Must Fix)
├── Product files updated?
├── All sections complete?
└── No critical violations?

Warnings (Should Fix)
├── Code quality issues
├── Too many TODOs
├── Too many debug prints
├── Missing documentation
└── Few tests
```

### Detailed Checks

```
✓ Product Files
  - prd.md updated
  - constraints.md updated
  - user_flows.md updated

✓ Code Quality
  - TODOs < 10
  - No debug prints
  - No dead code

✓ Git Status
  - Commits are atomic
  - Commit messages are clear
  - Branch is clean

✓ Documentation
  - Feature README exists
  - Code comments are clear
  - Changes documented

✓ Tests
  - At least 5 test files
  - No failing tests
  - Coverage is reasonable
```

### Merge Decision

```json
{
  "status": "approved|warning|blocked",
  "blockers": [],
  "warnings": [],
  "summary": {
    "checks_passed": "5/5",
    "merge_status": "approved",
    "next_step": "Ready to merge to main"
  }
}
```

---

## Hook Execution Flow

### Example: Adding Authentication Feature

```
1. User submits PRD for auth feature

   → user_prompt_submit.py
     ✓ Validates auth_prd section exists
     ✓ Loads success patterns from ai/patterns/
     ✓ Activates: Flutter Architect + Backend Engineer
     ✓ Sets token budget: 32,000 tokens

2. PRD validation

   → prd_validator.py
     ✓ Checks auth flows defined
     ✓ Checks success metrics (e.g., "login < 2s")
     ✓ Checks non-goals (e.g., "not supporting OAuth")

3. Code generation by agents

   → Claude Code + Agents create:
     - mobile/lib/features/authentication/
     - backend/api/controllers/auth.py
     - Tests for all components

4. Before tools execute

   → pre_tool_use.py
     ✓ Validates file paths in mobile/
     ✓ Checks for hardcoded secrets
     ✓ Ensures not modifying product/

5. After files created

   → post_tool_use.py
     ✓ Dart syntax check (dart analyze)
     ✓ Format validation
     ✓ Pattern check
     ✓ Update training metrics

6. Performance validation

   → flutter_performance_guard.py
     ✓ Verify login screen startup < 3s
     ✓ Memory usage < 150MB
     ✓ Check APK size impact

7. Security validation

   → security_scanner.py
     ✓ No hardcoded passwords
     ✓ Using HTTPS for API
     ✓ Using bcrypt for password hashing

8. Test coverage

   → test_enforcer.py
     ✓ 12 test files created
     ✓ Estimated coverage 85%
     ✓ All UI tests present

9. Visual regression

   → golden_test_runner.py
     ✓ Login screen screenshots added
     ✓ Signup screen screenshots added

10. Final merge check

    → stop_validator.py
      ✓ product/prd.md updated
      ✓ product/constraints.md has auth limits
      ✓ All 9 previous checks pass
      ✓ Merge approved!
```

---

## Integration with Claude Code

Hooks integrate with Claude Code through environment variables:

```bash
# Hook invocation
WORKSPACE_ROOT=/path/to/project \
USER_PROMPT="Add login screen" \
python ai/hooks/user_prompt_submit.py
```

### Environment Variables

```
WORKSPACE_ROOT   - Path to project root
USER_PROMPT      - User's request text
OPERATION        - JSON operation to validate
OUTPUT           - JSON output to validate
```

### Hook Response Format

All hooks return JSON:

```json
{
  "status": "approved|warning|blocked|failed",
  "timestamp": "2026-01-13T10:30:00Z",
  "checks": { ... },
  "issues": [ ... ],
  "metrics": { ... }
}
```

---

## Hook Configuration

### Customizing Budgets

Edit `product/performance_budget.md`:

```markdown
## App Size Budget
- Total APK/IPA: 25 MB
- Per-feature limit: 5 MB

## Startup Performance  
- Cold start: < 3 seconds
- Warm start: < 1 second
- Time to Interactive: < 2 seconds
```

### Customizing Policies

Edit `ai/policies.md`:

```markdown
## Testing Policy
- Minimum unit test coverage: 80%
- Minimum widget test coverage: 60%
- All API endpoints must have integration tests
```

### Disabling Checks

Set environment variable:

```bash
SKIP_GOLDEN_TESTS=true  # Skip golden test runner
SKIP_SECURITY_SCAN=true # Skip security scanner
```

---

## Common Hook Failures

### PRD Validator Failures

```
Issue: "PRD missing sections: Success Metrics"
Fix: Add specific, measurable metrics to product/prd.md
```

### Pre-Tool Use Failures

```
Issue: "Hardcoded API key detected in mobile/lib/services/api.dart"
Fix: Move API key to environment configuration
```

### Performance Guard Failures

```
Issue: "App size 28.5MB exceeds budget 25MB"
Fix: Reduce dependencies or enable tree-shaking
```

### Security Scanner Failures

```
Issue: "http:// protocol detected for API calls"
Fix: Change http:// to https:// for all external calls
```

### Test Enforcer Failures

```
Issue: "No tests found for widget_builder.dart"
Fix: Create mobile/test/widget/widget_builder_test.dart
```

---

## Hook Maintenance

### Adding a New Hook

1. Create file: `ai/hooks/my_new_hook.py`
2. Implement main() function returning JSON
3. Add to HOW_IT_WORKS.md workflow
4. Document in this file
5. Update stop_validator.py to call new hook

### Updating Hook Logic

```python
# Example: Add new check to performance_guard.py

def check_build_time(self) -> Tuple[bool, Optional[str], Dict]:
    """Check build time doesn't exceed budget."""
    # Implementation
    pass

# Then add to validate_performance()
checks = [
    self.check_app_size(),
    self.check_build_time(),  # New check
    # ... other checks
]
```

### Testing Hooks Locally

```bash
cd /home/devmahnx/ai-flutter-fullstack-blueprint

# Test user_prompt_submit
WORKSPACE_ROOT=. USER_PROMPT="Add login screen" python ai/hooks/user_prompt_submit.py

# Test prd_validator
WORKSPACE_ROOT=. python ai/hooks/prd_validator.py

# Test security scanner
WORKSPACE_ROOT=. python ai/hooks/security_scanner.py
```

---

## Success Metrics

Hooks are working well when:

✅ Developers can't submit PRDs with missing sections  
✅ All generated code passes syntax checks  
✅ No secrets ever reach the repository  
✅ Performance budgets are consistently met  
✅ Test coverage stays > 80%  
✅ Merges to main are high-quality  
✅ Training data captures successful patterns  

---

## Next Steps (Phase 3)

- Implement agent configuration system
- Create agent-specific prompts
- Build orchestrator for agent delegation
- Create CI/CD integration


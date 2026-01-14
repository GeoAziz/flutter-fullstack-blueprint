# Agents System Reference

Complete specification for the 7 specialized AI agents that execute feature implementation.

## Agents Overview

| Agent | Role | Tools | Activation | Time |
|-------|------|-------|------------|------|
| **Orchestrator** | Master coordinator | All | Always | 60 min |
| **Flutter Architect** | State management | Code gen, refactor | Features | 15 min |
| **Widget Builder** | UI implementation | Code gen, test | Features | 20 min |
| **Backend Engineer** | API & logic | Code gen, test | Features | 20 min |
| **Platform Engineer** | Native iOS/Android | Code gen, test | Conditional | 25 min |
| **Test Engineer** | Testing | Test creation, analysis | Features | 15 min |
| **Chaos Agent** | Resilience testing | Chaos simulation, analysis | Release | 40 min |

## Agent Workflow

```
User submits feature request
    ↓
Orchestrator receives delegation
    ↓
Orchestrator analyzes requirements
    ↓
Orchestrator determines agent roster
    ↓
Orchestrator delegates to agents (parallel execution)
    ├─ Flutter Architect: Design state management (15 min)
    ├─ Backend Engineer: Implement APIs (20 min)
    ├─ Widget Builder: Create screens (20 min)
    ├─ Test Engineer: Write tests (15 min)
    └─ (Optional) Platform Engineer: Native code (25 min)
    ↓
All agents complete
    ↓
Orchestrator synthesizes results
    ↓
Quality gates validation
    ├─ Post-tool validation
    ├─ Performance check
    ├─ Security scan
    ├─ Test coverage
    └─ Golden tests
    ↓
Final merge check
    ↓
Merge to main
```

## Agent Capabilities Matrix

### Code Generation
| Agent | Dart | Python | Swift | Kotlin | SQL |
|-------|------|--------|-------|--------|-----|
| Flutter Architect | ✅ | - | - | - | - |
| Widget Builder | ✅ | - | - | - | - |
| Backend Engineer | - | ✅ | - | - | ✅ |
| Platform Engineer | ✅ | - | ✅ | ✅ | - |
| Test Engineer | ✅ | ✅ | ✅ | ✅ | - |

### Responsible Directories
| Agent | Owns |
|-------|------|
| Orchestrator | - (coordinates) |
| Flutter Architect | `lib/state/` |
| Widget Builder | `lib/features/` |
| Backend Engineer | `backend/` |
| Platform Engineer | `ios/`, `android/` |
| Test Engineer | `test/` |
| Chaos Agent | chaos tests |

### Tool Access
```
Orchestrator    → All tools
Architect       → Code gen, refactor
Widget Builder  → Code gen, refactor, test
Backend Eng     → Code gen, refactor, test
Platform Eng    → Code gen, native tools
Test Engineer   → Code gen, test tools
Chaos Agent     → Chaos simulation tools
```

## Agent Activation Patterns

### Always-On
- **Orchestrator** - Coordinates every feature

### Feature-Triggered (automatic with features)
- **Flutter Architect** - State needed
- **Widget Builder** - UI needed
- **Backend Engineer** - API needed
- **Test Engineer** - Tests needed

### Conditional (based on requirement)
- **Platform Engineer** - Native capability needed
  - Camera
  - Location
  - Biometrics
  - Sensors
  - Native performance

### On-Demand
- **Chaos Agent** - Resilience testing
  - Pre-release
  - Performance regression
  - After critical bugs

## Agent Parallelization

Maximum parallel agents: 4

```
Parallel group 1 (0-15 min):
├─ Flutter Architect (15 min)
├─ Backend Engineer (20 min)  → Extends to 20 min
└─ Test Engineer (15 min)

Sequential:
└─ Widget Builder (20 min)  → Depends on Architect (15 + 20 = 35 min)

Result: Feature complete in ~35-40 minutes
```

### Dependency Graph
```
                    ┌─ Architect ─────────┐
                    │                     │
User PRD → Orchestrator                   │
                    │         ┌─ Widget Builder ─┐
                    │         │                  │
                    ├─ Backend Engineer         │
                    │                           │
                    ├─ Test Engineer ───────────┤
                    │                           │
                    │     (if needed)           │
                    └─ Platform Engineer       │
                            ↓
                        Quality Gates
                            ↓
                        stop_validator
                            ↓
                        Merge to main
```

## Agent Communication Protocol

### Request Format
```json
{
  "agent": "flutter_architect",
  "task": "Design state management for login feature",
  "context": {
    "prd": "...",
    "constraints": "...",
    "patterns": "..."
  },
  "deadline_minutes": 15,
  "blockers_from": [],
  "outputs_for": ["widget_builder", "test_engineer"]
}
```

### Response Format
```json
{
  "agent": "flutter_architect",
  "status": "completed",
  "timestamp": "2026-01-13T11:30:00Z",
  "outputs": {
    "files_created": [
      "lib/state/providers/auth_provider.dart",
      "lib/state/models/auth_state.dart"
    ],
    "files_modified": [],
    "summary": "Created Riverpod providers for auth with 3 models",
    "metrics": {
      "execution_time_seconds": 450,
      "lines_of_code": 320,
      "test_coverage": 0.92
    }
  },
  "quality_checks": {
    "syntax": "passed",
    "format": "passed",
    "patterns": "passed",
    "tests": "passed"
  },
  "blockers": [],
  "next_agent": "widget_builder"
}
```

## Integration with Orchestrator

### Agent Roster Decision

```python
def determine_agents(prd):
    agents = []
    
    if prd.requires_state_management:
        agents.append("flutter_architect")
    
    if prd.requires_ui:
        agents.append("widget_builder")
    
    if prd.requires_api:
        agents.append("backend_engineer")
    
    if prd.requires_native:
        agents.append("platform_channel_engineer")
    
    if prd.requires_tests:
        agents.append("test_engineer")
    
    return agents
```

### Execution Orchestration

```
for agent in parallel_agents:
    start_agent_task(agent)

wait_for_all_agents()

for output in agent_outputs:
    validate_output(output)
    if validation_fails:
        request_fix(agent, output)
        if fix_fails:
            escalate_to_human()

synthesize_outputs()
run_quality_gates()
```

### Agent Handoff

```
[Architect finishes]
    → Architect outputs: auth_provider.dart, auth_state.dart
    → Widget Builder needs these
    → Widget Builder starts: "Create login screen using auth_provider"
    → Orchestrator ensures Widget Builder has Architect outputs
```

## Agent Failure Modes

### Timeout
```
Agent takes > max_time → Timeout error
→ Orchestrator requests summary of progress
→ Escalate to human if critical
```

### Quality Gate Failure
```
Agent output fails hook → Quality issue
→ Orchestrator requests fix
→ Agent revises → Resubmit
→ If 3 failures → Escalate
```

### Dependency Not Ready
```
Agent X needs output from Agent Y
Y is still running → Wait up to deadline
Y times out → Escalate
Y produces wrong format → Request fix
```

### Invalid Output Format
```
Output doesn't match expected schema
→ Request clarification
→ Agent regenerates
→ If still invalid → Human review
```

## Monitoring & Metrics

### Agent Performance
```
metrics = {
  "average_execution_time": "15 min",
  "success_rate": "96%",
  "quality_gate_pass_rate": "94%",
  "first_attempt_success": "89%",
}
```

### Agent Effectiveness
```
training_data = {
  "lines_of_code_per_minute": 10.5,
  "test_coverage_average": 0.87,
  "performance_violations": 0,
  "security_issues": 0,
}
```

### Agent Specialization
```
[Agent performance over time]
├─ Early attempts: Low success rate
├─ After 10 features: High success rate
├─ After 50 features: Expert level
└─ After 100 features: Specialized
```

## Agent Customization

### Creating Custom Prompt
```markdown
# Agent Prompt Template

## Role
[Your role and responsibilities]

## Constraints
[Rules you must follow]

## Tools
[Tools you have access to]

## Success Criteria
[How success is measured]

## Examples
[Example outputs]
```

### Agent Activation Trigger
```json
{
  "trigger": "feature_requires_X",
  "condition": "prd.section_X.contains('keyword')",
  "agent": "custom_agent",
  "parameters": {
    "param1": "value1"
  }
}
```

## Next Steps (Phase 4)

- Implement agent execution framework
- Create agent communication channels
- Add agent monitoring/logging
- Build agent dashboard
- Implement agent handoff protocol
- Create agent failure recovery

## Success Metrics

✅ Agent coordination: Zero conflicts  
✅ Parallel execution: 4 agents simultaneous  
✅ Handoff success: > 95%  
✅ Quality gates: > 90% first-pass  
✅ Feature time: 30-45 minutes  


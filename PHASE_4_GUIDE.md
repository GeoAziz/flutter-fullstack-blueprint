# Phase 4: Counter App Implementation Guide

**Status:** 🚀 IN PROGRESS  
**Started:** January 13, 2026  
**Goal:** Validate entire AI Flutter blueprint system end-to-end  
**Expected Duration:** 1-2 weeks

---

## Overview

Phase 4 implements a complete counter app feature using the entire AI orchestration system. This validates:

✅ All 9 hooks execute correctly  
✅ All 7 agents coordinate properly  
✅ Quality gates enforce standards  
✅ End-to-end workflow successful  

---

## Architecture

### What We're Building

```
Counter App Architecture
========================

┌─────────────────────────────────────┐
│         User Interface              │
│  ┌─────────────┐  ┌─────────────┐  │
│  │  Display    │  │  Settings   │  │
│  │  Counter    │  │  Theme      │  │
│  └──────┬──────┘  └──────┬──────┘  │
└─────────┼──────────────────┼────────┘
          │                  │
┌─────────┴──────────────────┴────────┐
│    State Management (Riverpod)      │
│  ┌──────────────────────────────┐  │
│  │  counterProvider             │  │
│  │  maxProvider                 │  │
│  │  minProvider                 │  │
│  │  statisticsProvider          │  │
│  │  themeProvider               │  │
│  └─────────────┬────────────────┘  │
└────────────────┼───────────────────┘
                 │
┌────────────────┴───────────────────┐
│    Data Persistence Layer          │
│  ┌──────────────────────────────┐  │
│  │  Local Storage (Hive/Box)    │  │
│  │  - Counter value             │  │
│  │  - Statistics                │  │
│  │  - Theme preference          │  │
│  └──────────────────────────────┘  │
└────────────────────────────────────┘
```

### State Management Strategy

**Riverpod Providers:**

```dart
// Basic state
final counterProvider = StateNotifierProvider<CounterNotifier, int>((ref) {
  return CounterNotifier(0);
});

// Computed values
final maxProvider = StateProvider<int>((ref) {
  final counter = ref.watch(counterProvider);
  // Calculate max from history
  return maxCount;
});

final minProvider = StateProvider<int>((ref) {
  final counter = ref.watch(counterProvider);
  // Calculate min from history
  return minCount;
});

final averageProvider = StateProvider<double>((ref) {
  // Calculate average from history
  return average;
});

// Settings
final themeProvider = StateProvider<bool>((ref) {
  // true = dark, false = light
  return isDarkMode;
});

// Persistence
final persistenceProvider = Provider<CounterRepository>((ref) {
  return CounterRepository(); // Hive-backed storage
});
```

---

## Implementation Phases

### Phase 4A: Architecture & Design (Days 1-2)

**Goal:** Define structure and get approval from Flutter Architect agent

**Deliverables:**

1. **State Models** (`mobile/lib/features/counter/models/`)
   - `counter_model.dart` - Counter data structure
   - `statistics_model.dart` - Stats data structure

2. **State Management** (`mobile/lib/features/counter/providers/`)
   - `counter_provider.dart` - Riverpod providers
   - `statistics_provider.dart` - Computed stats
   - `theme_provider.dart` - Theme management

3. **Repository** (`mobile/lib/features/counter/data/`)
   - `counter_repository.dart` - Local storage abstraction

4. **Agents Activated:**
   - ✅ Orchestrator (overall coordination)
   - ✅ Flutter Architect (state management design)
   - ✅ Backend Engineer (data persistence design)

**Execution Time:** 2-3 hours

**Quality Gates:**
- prd_validator.py checks PRD completeness ✅ (already done)
- pre_tool_use.py validates file paths ✅ (starts checking)

**Deliverables Checklist:**
- [ ] All models defined
- [ ] All providers designed
- [ ] Repository interface clear
- [ ] Architecture approved by Architect agent

---

### Phase 4B: Implementation (Days 3-6)

**Goal:** Build complete counter feature with all components

#### Day 3-4: State & Models

**Deliverables:**

1. **Counter StateNotifier** (`mobile/lib/features/counter/providers/counter_notifier.dart`)
   ```dart
   class CounterNotifier extends StateNotifier<int> {
     CounterNotifier(this.repository) : super(0) {
       _init();
     }
     
     final CounterRepository repository;
     
     Future<void> _init() async {
       // Load persisted count
       final saved = await repository.getCounter();
       state = saved;
     }
     
     Future<void> increment() async {
       state++;
       await repository.saveCounter(state);
     }
     
     Future<void> decrement() async {
       if (state > 0) {
         state--;
         await repository.saveCounter(state);
       }
     }
     
     Future<void> reset() async {
       state = 0;
       await repository.reset();
     }
   }
   ```

2. **Statistics Calculation** (`mobile/lib/features/counter/providers/statistics_notifier.dart`)
   ```dart
   class StatisticsNotifier extends StateNotifier<Statistics> {
     // Tracks current, max, min, average
     // Updates on each counter change
     // Persists to storage
   }
   ```

3. **Data Models** (`mobile/lib/features/counter/models/`)
   - Counter model with id, value, timestamp
   - Statistics model with current, max, min, average

4. **Repository** (`mobile/lib/features/counter/data/counter_repository.dart`)
   - Uses Hive for local storage
   - Methods: getCounter, saveCounter, reset, getStatistics

**Agents Activated:**
- ✅ Flutter Architect (provider implementation)
- ✅ Backend Engineer (repository implementation)

**Execution Time:** 3-4 hours

**Quality Gates:**
- post_tool_use.py validates Dart syntax ✅
- security_scanner.py checks for secrets ✅
- pre_tool_use.py validates paths ✅

**Deliverables Checklist:**
- [ ] CounterNotifier fully implemented
- [ ] StatisticsNotifier fully implemented
- [ ] All models defined
- [ ] Repository implemented with Hive
- [ ] All code passes syntax check

---

#### Day 5-6: UI & Integration

**Deliverables:**

1. **Counter Screen** (`mobile/lib/features/counter/presentation/screens/counter_screen.dart`)
   ```dart
   class CounterScreen extends ConsumerWidget {
     @override
     Widget build(BuildContext context, WidgetRef ref) {
       final count = ref.watch(counterProvider);
       final isDark = ref.watch(themeProvider);
       
       return Scaffold(
         appBar: AppBar(title: Text('Counter')),
         body: Center(
           child: Column(
             mainAxisAlignment: MainAxisAlignment.center,
             children: [
               Text('$count', style: Theme.of(context).textTheme.displayLarge),
               SizedBox(height: 40),
               Row(
                 mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                 children: [
                   ElevatedButton(onPressed: () => ref.read(counterProvider.notifier).decrement(), child: Text('-')),
                   ElevatedButton(onPressed: () => ref.read(counterProvider.notifier).increment(), child: Text('+')),
                 ],
               ),
             ],
           ),
         ),
       );
     }
   }
   ```

2. **Statistics Widget** (`mobile/lib/features/counter/presentation/widgets/statistics_widget.dart`)
   - Display current, max, min, average
   - Update in real-time
   - Show reset button

3. **Settings Screen** (`mobile/lib/features/counter/presentation/screens/settings_screen.dart`)
   - Theme toggle (light/dark)
   - Reset button
   - About info

4. **Navigation** (`mobile/lib/main.dart`)
   - Bottom navigation for main/settings
   - Theme provider wired to MaterialApp

**Agents Activated:**
- ✅ Flutter Widget Builder (all UI components)
- ✅ Flutter Architect (theme integration)

**Execution Time:** 3-4 hours

**Quality Gates:**
- post_tool_use.py validates Dart syntax ✅
- security_scanner.py checks for hardcoded values ✅
- flutter_performance_guard.py checks pubspec ✅

**Deliverables Checklist:**
- [ ] Counter screen fully functional
- [ ] Statistics display working
- [ ] Settings screen complete
- [ ] Theme switching works
- [ ] Navigation configured
- [ ] All UI passes syntax check
- [ ] No hardcoded strings (use i18n)

---

### Phase 4C: Testing (Days 7-8)

**Goal:** Achieve 85%+ unit and 60%+ widget test coverage

**Deliverables:**

1. **Unit Tests** (`mobile/test/features/counter/`)
   - `counter_notifier_test.dart` - State management logic
   - `statistics_notifier_test.dart` - Statistics calculations
   - `counter_repository_test.dart` - Data persistence

   **Tests to include:**
   ```dart
   group('CounterNotifier', () {
     test('increment increases counter', () async { });
     test('decrement decreases counter', () async { });
     test('decrement does not go below 0', () async { });
     test('counter persists after save', () async { });
     test('counter loads from storage', () async { });
     test('reset clears counter', () async { });
   });
   ```

2. **Widget Tests** (`mobile/test/features/counter/`)
   - `counter_screen_test.dart` - Counter UI
   - `statistics_widget_test.dart` - Stats display
   - `settings_screen_test.dart` - Settings UI

   **Tests to include:**
   ```dart
   group('CounterScreen', () {
     testWidgets('displays counter value', (WidgetTester tester) async { });
     testWidgets('increment button increases counter', (WidgetTester tester) async { });
     testWidgets('decrement button decreases counter', (WidgetTester tester) async { });
     testWidgets('statistics display updates', (WidgetTester tester) async { });
     testWidgets('theme toggle works', (WidgetTester tester) async { });
   });
   ```

3. **Golden Tests** (`mobile/test/goldens/`)
   - `counter_screen_light.png` - Light theme baseline
   - `counter_screen_dark.png` - Dark theme baseline
   - `statistics_widget.png` - Stats widget baseline
   - `settings_screen.png` - Settings screen baseline

   **Setup:**
   ```dart
   goldenFileComparator = LocalFileComparator(Uri.parse('goldenTest/'));
   
   testWidgets('counter screen golden', (WidgetTester tester) async {
     await tester.pumpWidget(const MyApp());
     await expectLater(
       find.byType(CounterScreen),
       matchesGoldenFile('counter_screen_light.png'),
     );
   });
   ```

**Agents Activated:**
- ✅ Test Engineer (all test creation and coverage validation)

**Execution Time:** 3-4 hours

**Quality Gates:**
- test_enforcer.py checks coverage (target: 85% unit, 60% widget) ✅
- golden_test_runner.py validates golden setup ✅
- post_tool_use.py validates Dart syntax ✅

**Deliverables Checklist:**
- [ ] 20+ unit tests written
- [ ] 15+ widget tests written
- [ ] 4+ golden tests baseline created
- [ ] Coverage: ≥ 85% unit, ≥ 60% widget
- [ ] All tests pass
- [ ] Golden tests baseline established

---

### Phase 4D: Quality Gates & Validation (Day 9)

**Goal:** Ensure all quality requirements met before merge

#### Step 1: Performance Validation

**Command:**
```bash
cd mobile
flutter build apk --release --analyze-size
```

**Quality Gate:**
- `flutter_performance_guard.py` validates:
  - App size: ≤ 25 MB ✅
  - Cold start: ≤ 3 seconds ✅
  - Warm start: ≤ 1 second ✅
  - Memory: ≤ 150 MB ✅
  - FPS: ≥ 60 (golden tests) ✅

**Expected Output:**
```json
{
  "status": "passed",
  "metrics": {
    "app_size_mb": 18.5,
    "cold_start_seconds": 2.1,
    "warm_start_seconds": 0.8,
    "memory_mb": 85,
    "fps": 60
  }
}
```

**Checklist:**
- [ ] All performance metrics meet targets
- [ ] flutter_performance_guard.py passes
- [ ] No warnings in output

---

#### Step 2: Security Validation

**Command:**
```bash
cd mobile
python3 ../ai/hooks/security_scanner.py
```

**Quality Gate:**
- `security_scanner.py` validates:
  - No hardcoded secrets ✅
  - No dangerous code patterns ✅
  - No unencrypted HTTP ✅
  - Secure storage for sensitive data ✅

**Expected Output:**
```json
{
  "status": "passed",
  "findings": [],
  "critical": 0,
  "high": 0,
  "medium": 0
}
```

**Checklist:**
- [ ] No critical findings
- [ ] No high findings
- [ ] All medium findings addressed
- [ ] security_scanner.py passes

---

#### Step 3: Test Coverage Validation

**Command:**
```bash
cd mobile
flutter test --coverage
python3 ../ai/hooks/test_enforcer.py
```

**Quality Gate:**
- `test_enforcer.py` validates:
  - Unit coverage: ≥ 85% ✅
  - Widget coverage: ≥ 60% ✅
  - All features tested ✅

**Expected Output:**
```json
{
  "status": "passed",
  "unit_coverage": 87.5,
  "widget_coverage": 71.2,
  "untested_code": []
}
```

**Checklist:**
- [ ] Unit coverage ≥ 85%
- [ ] Widget coverage ≥ 60%
- [ ] No untested code paths
- [ ] test_enforcer.py passes

---

#### Step 4: Visual Regression Validation

**Command:**
```bash
cd mobile
flutter test test/goldens/ --update-goldens
python3 ../ai/hooks/golden_test_runner.py
```

**Quality Gate:**
- `golden_test_runner.py` validates:
  - Golden tests exist ✅
  - Baselines established ✅
  - Visual regression detection ready ✅

**Expected Output:**
```json
{
  "status": "passed",
  "golden_tests": 4,
  "baselines_established": 4,
  "visual_coverage": 75
}
```

**Checklist:**
- [ ] 4+ golden tests created
- [ ] All baselines established
- [ ] Visual coverage > 50%
- [ ] golden_test_runner.py passes

---

#### Step 5: Final Merge Validation

**Command:**
```bash
python3 ai/hooks/stop_validator.py
```

**Quality Gate:**
- `stop_validator.py` final check:
  - Product files updated ✅
  - Code quality > 90% ✅
  - Git status clean ✅
  - Documentation complete ✅
  - All tests pass ✅

**Expected Output:**
```json
{
  "status": "approved",
  "blockers": [],
  "warnings": [],
  "checks": {
    "product_files": "updated",
    "code_quality": 92,
    "git_status": "clean",
    "documentation": "complete",
    "tests": "passing"
  }
}
```

**Checklist:**
- [ ] No blockers
- [ ] All checks passed
- [ ] stop_validator.py approves merge
- [ ] Ready for production

---

### Phase 4E: Documentation & Reporting (Day 10)

**Goal:** Complete end-to-end workflow documentation

**Deliverables:**

1. **PHASE_4_COMPLETE.md**
   - Implementation summary
   - Metrics achieved
   - Issues encountered
   - Lessons learned
   - Recommendations for Phase 5

2. **COUNTER_APP_WALKTHROUGH.md**
   - Step-by-step implementation guide
   - Code examples
   - Architecture decisions
   - Troubleshooting tips

3. **SYSTEM_VALIDATION_REPORT.md**
   - All hooks executed (9/9)
   - All agents coordinated (7/7)
   - All quality gates passed
   - Metrics summary
   - System readiness assessment

4. **TROUBLESHOOTING_GUIDE.md**
   - Common errors and solutions
   - Hook failures and recovery
   - Agent coordination issues
   - Performance troubleshooting
   - Security scanning issues

**Checklist:**
- [ ] Walkthrough complete
- [ ] All metrics documented
- [ ] All decisions captured
- [ ] Lessons learned recorded
- [ ] Ready for Phase 5

---

## Quality Gate Workflow

### Complete Validation Sequence

```
Step 1: Entry Point (user_prompt_submit.py)
├─ Validate counter_prd.md exists
├─ Check constraints defined
├─ Load product context
└─ Inject context for agents
  ↓ Result: ✅ PASS or ❌ BLOCK

Step 2: PRD Validation (prd_validator.py)
├─ Check all 9 sections complete
├─ Verify metrics measurable
├─ Verify features have acceptance criteria
└─ Check non-goals documented
  ↓ Result: ✅ PASS or ❌ BLOCK

Step 3: Operation Safety (pre_tool_use.py - ongoing)
├─ Validate file paths safe
├─ Check no hardcoded secrets
├─ Verify no dangerous commands
└─ Rate limit checks
  ↓ Result: ✅ ALLOWED or ❌ BLOCKED

Step 4: Output Quality (post_tool_use.py - continuous)
├─ Verify Dart syntax valid
├─ Check Python syntax (if any)
├─ Validate code formatting
├─ Update training data
└─ Check import safety
  ↓ Result: ✅ PASS or ❌ NEEDS FIXING

Step 5: Performance (flutter_performance_guard.py)
├─ Check app size ≤ 25 MB
├─ Verify cold start ≤ 3s
├─ Verify warm start ≤ 1s
├─ Check memory ≤ 150 MB
└─ Verify FPS ≥ 60
  ↓ Result: ✅ PASS or ⚠️ WARNING or ❌ FAIL

Step 6: Security (security_scanner.py)
├─ Scan for hardcoded secrets
├─ Check for dangerous patterns
├─ Verify encrypted storage
├─ Check secure communication
└─ Validate dependencies
  ↓ Result: ✅ PASS or ⚠️ MEDIUM or ❌ CRITICAL

Step 7: Tests (test_enforcer.py)
├─ Check unit coverage ≥ 85%
├─ Check widget coverage ≥ 60%
├─ Verify test quality
└─ Find untested code
  ↓ Result: ✅ PASS or ❌ NEEDS MORE TESTS

Step 8: Visual (golden_test_runner.py)
├─ Find golden tests
├─ Verify baselines exist
├─ Check setup correct
└─ Estimate visual coverage
  ↓ Result: ✅ PASS or ⚠️ INCOMPLETE

Step 9: Final Gate (stop_validator.py)
├─ Check product files updated
├─ Verify code quality
├─ Check git status clean
├─ Verify documentation complete
└─ Ensure all tests pass
  ↓ Result: ✅ APPROVED or ⚠️ WARNING or ❌ BLOCKED

Final: Merge to main ✅
```

---

## Success Criteria

### Functional Success ✅
- [ ] Counter increments correctly
- [ ] Counter decrements correctly
- [ ] Counter persists across restarts
- [ ] Statistics calculate accurately
- [ ] Theme toggle works
- [ ] Reset clears all data

### System Validation Success ✅
- [ ] user_prompt_submit.py passes
- [ ] prd_validator.py passes
- [ ] pre_tool_use.py allows all operations
- [ ] post_tool_use.py validates all output
- [ ] flutter_performance_guard.py passes
- [ ] security_scanner.py finds 0 critical
- [ ] test_enforcer.py achieves targets
- [ ] golden_test_runner.py establishes baselines
- [ ] stop_validator.py approves merge

### Quality Success ✅
- [ ] Performance: All metrics met
- [ ] Security: 0 critical findings
- [ ] Testing: 85% unit, 60% widget
- [ ] Visual: 4+ golden tests baseline
- [ ] Documentation: Complete

### Agent Coordination Success ✅
- [ ] Orchestrator coordinates all phases
- [ ] Flutter Architect designs state management
- [ ] Flutter Widget Builder implements UI
- [ ] Backend Engineer designs persistence
- [ ] Test Engineer creates complete suite
- [ ] All agents handoff correctly
- [ ] No coordination failures

### Overall Success ✅
- [ ] Complete feature built end-to-end
- [ ] All 9 hooks pass their validations
- [ ] All 7 agents work together successfully
- [ ] All quality gates pass with flying colors
- [ ] System proven production-ready
- [ ] Ready to build real features in Phase 5+

---

## Timeline & Milestones

| Date | Milestone | Status |
|------|-----------|--------|
| Day 1-2 | Phase 4A: Architecture & Design | ⏳ PENDING |
| Day 3-4 | Phase 4B Part 1: State & Models | ⏳ PENDING |
| Day 5-6 | Phase 4B Part 2: UI & Integration | ⏳ PENDING |
| Day 7-8 | Phase 4C: Testing | ⏳ PENDING |
| Day 9 | Phase 4D: Quality Gates | ⏳ PENDING |
| Day 10 | Phase 4E: Documentation | ⏳ PENDING |

---

## Risk Mitigation

### Potential Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| Agent coordination failure | Medium | High | Detailed logging, step-by-step validation |
| Performance targets missed | Low | High | Early performance testing, optimization |
| Test coverage gaps | Medium | Medium | Clear test plan, coverage tracking |
| Visual regression missed | Low | Medium | Golden test baselines, comparison |
| Security findings | Low | High | Security scanning early and often |

---

## Next Steps (After Phase 4)

### Phase 5: Templates & Patterns
- Extract successful patterns from counter app
- Create prompt templates for common features
- Build pattern library for reuse
- Setup training data collection

### Phase 6: Launch
- Security audit complete
- Performance optimization final round
- Documentation polish
- Launch preparation

---

**Phase 4 Status:** 🚀 READY TO START  
**Created:** January 13, 2026  
**Next Action:** Begin Phase 4A with Flutter Architect agent


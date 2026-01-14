# Project Structure Guide

This document provides a complete map of the AI Flutter Full-Stack Blueprint repository structure.

## 📂 Root Level

```
ai-flutter-fullstack-blueprint/
├── README.md                   ← Start here! Overview & quick start
├── CONCEPT.md                  ← Why this approach matters
├── HOW_IT_WORKS.md            ← Complete technical workflow
├── QUICKSTART.md              ← 30-minute setup guide
├── INITIALIZATION.md          ← Phase checklist
├── PHASE_1_COMPLETE.md        ← Status & metrics
├── PROJECT_STRUCTURE.md       ← This file
│
├── product/                   ← HUMANS EDIT THIS (What to build)
├── mobile/                    ← AI Generates (Flutter app)
├── backend/                   ← AI Generates (APIs)
├── infra/                     ← AI Generates (DevOps)
└── ai/                        ← System Brain (Orchestration)
```

---

## 🎯 product/ - The Human Domain

Only humans edit this folder. Everything else is AI-generated based on these specifications.

```
product/
├── prd.md                     ← Product Requirements Document
│   - Problem statement
│   - User personas
│   - Success metrics
│   - Core features
│   - Technical constraints
│   - Non-goals
│   - User flows reference
│   - Design requirements
│   - Execution metrics (auto-updated)
│
├── user_flows.md              ← Detailed User Journey Maps
│   - Flow templates
│   - Happy paths
│   - Error scenarios
│   - Edge cases
│   - Performance targets
│
├── ui_kit.md                  ← Design System Specification
│   - Color palette
│   - Typography
│   - Spacing system
│   - Component specifications
│   - Animation guidelines
│   - Accessibility requirements
│
├── constraints.md             ← Technical & Business Limits
│   - Platform requirements
│   - Performance budgets
│   - Security policies
│   - Offline capabilities
│   - Third-party services
│   - Team/timeline constraints
│
├── non_goals.md               ← What We Won't Build
│   - Exclusions with rationale
│   - Impact analysis
│   - Alternative solutions
│   - Future reconsiderations
│
└── performance_budget.md      ← Measurable Performance Targets
    - App size limits
    - Startup performance
    - Runtime performance
    - Network performance
    - Build performance
    - Performance enforcement
```

**Usage:**
1. Update these files when requirements change
2. AI reads these files to understand what to build
3. Hooks validate completeness before AI processes

---

## 📱 mobile/ - Flutter Application

AI generates this entire folder based on product requirements.

```
mobile/
├── lib/
│   ├── main.dart              ← App entry point (generated)
│   │
│   ├── app/                   ← Application-level config
│   │   ├── app.dart           (ThemeData, routing, providers)
│   │   ├── router.dart        (Route definitions, guards)
│   │   ├── config.dart        (Environment config, feature flags)
│   │   └── app_lifecycle.dart (Lifecycle handling)
│   │
│   ├── features/              ← Feature modules (one per folder)
│   │   ├── authentication/
│   │   │   ├── screens/       (Full-page widgets)
│   │   │   ├── widgets/       (Feature components)
│   │   │   ├── providers/     (Riverpod state)
│   │   │   ├── models/        (Data models)
│   │   │   ├── services/      (Business logic)
│   │   │   └── README.md      (Feature documentation)
│   │   │
│   │   ├── home/
│   │   │   ├── screens/
│   │   │   ├── widgets/
│   │   │   ├── providers/
│   │   │   └── ...
│   │   │
│   │   └── [other features]/  (Same structure)
│   │
│   ├── state/                 ← Global state management
│   │   ├── providers/         (Global Riverpod providers)
│   │   ├── notifiers/         (StateNotifier implementations)
│   │   └── models/            (Shared data models)
│   │
│   ├── design_system/         ← UI Kit Implementation
│   │   ├── theme/             (Material 3 configuration)
│   │   ├── components/        (Reusable widgets)
│   │   ├── tokens/            (Design tokens)
│   │   └── styles/            (Text, shadow styles)
│   │
│   └── platform/              ← Native iOS/Android code
│       ├── channels/          (Method channel definitions)
│       ├── android/           (Kotlin implementations)
│       └── ios/               (Swift implementations)
│
├── test/                      ← Comprehensive Test Suite
│   ├── unit/                  (Business logic tests)
│   │   ├── providers/
│   │   ├── services/
│   │   └── models/
│   │
│   ├── widget/                (UI component tests)
│   │   ├── screens/
│   │   └── components/
│   │
│   ├── integration/           (End-to-end user flows)
│   │   └── [flow_name]_test.dart
│   │
│   └── goldens/               (Visual regression tests)
│       └── [widget_name].png
│
├── android/                   ← Android platform-specific
│   ├── app/src/main/kotlin/   (Kotlin implementations)
│   ├── app/src/main/res/      (Android resources)
│   └── build.gradle           (Android build config)
│
├── ios/                       ← iOS platform-specific
│   ├── Runner/                (Swift implementations)
│   ├── Runner/Assets.xcassets (iOS resources)
│   └── Podfile                (CocoaPods config)
│
├── pubspec.yaml               ← Flutter dependencies
├── analysis_options.yaml      ← Lint rules
└── README.md                  ← Setup and development guide
```

**Key Patterns:**
- Feature-based organization (easier to extract)
- Riverpod for all state (testable, compile-safe)
- Comprehensive tests (>80% coverage)
- Design system follows ui_kit.md

---

## 🔙 backend/ - APIs & Services

AI generates this folder to provide services for the mobile app.

```
backend/
├── api/                       ← HTTP API Endpoints
│   ├── controllers/           (Request handlers)
│   ├── middleware/            (Auth, logging, rate limiting)
│   ├── routes/                (Route definitions)
│   └── validators/            (Input validation)
│
├── domain/                    ← Core Business Logic
│   ├── entities/              (Domain objects)
│   ├── use_cases/             (Application logic)
│   └── interfaces/            (Repository contracts)
│
├── persistence/               ← Data Storage
│   ├── repositories/          (Data access)
│   ├── migrations/            (Schema versions)
│   ├── models/                (ORM models)
│   └── seeders/               (Test data)
│
├── contracts/                 ← API Specifications
│   ├── openapi.yaml           (API schema)
│   └── validators/            (Contract validation)
│
├── tests/                     ← Backend Test Suite
│   ├── unit/                  (Domain logic tests)
│   ├── integration/           (API integration tests)
│   └── e2e/                   (Complete scenarios)
│
└── README.md                  ← Backend setup guide
```

**Architecture Pattern:**
- Clean architecture (domain → use cases → repositories → infrastructure)
- OpenAPI for contract definition
- Comprehensive testing (unit + integration + e2e)

---

## ⚙️ infra/ - Infrastructure & DevOps

AI generates deployment, monitoring, and release automation.

```
infra/
├── ci/                        ← Continuous Integration
│   ├── github_workflows/      (GitHub Actions YAML)
│   │   ├── pr_validation.yml  (Test on PR)
│   │   ├── build_test.yml     (Build & test)
│   │   ├── release.yml        (Deploy to production)
│   │   └── performance.yml    (Performance monitoring)
│   │
│   ├── scripts/               (Automation scripts)
│   │   ├── build.sh
│   │   ├── test.sh
│   │   ├── deploy.sh
│   │   └── rollback.sh
│   │
│   └── config/                (CI Configuration)
│       ├── .env.example       (Environment template)
│       └── secrets.template   (Secrets template)
│
├── environments/              ← Environment Configurations
│   ├── dev.env                (Development)
│   ├── staging.env            (Staging/QA)
│   └── prod.env               (Production)
│
├── release/                   ← App Distribution
│   ├── fastlane/              (iOS/Android automation)
│   │   ├── Fastfile           (Deployment config)
│   │   ├── Appfile            (App identifiers)
│   │   └── screenshots.yml    (Screenshot generation)
│   │
│   ├── signing/               (Certificate management)
│   │   ├── ios/               (Provisioning profiles)
│   │   └── android/           (Keystores)
│   │
│   └── version_management/    (Versioning automation)
│       ├── bump.sh            (Version bumping)
│       └── CHANGELOG.md       (Release notes)
│
└── monitoring/                ← Observability
    ├── analytics/             (Event tracking)
    ├── crash_reporting/       (Error collection)
    ├── performance_monitoring/(Metrics collection)
    └── logs/                  (Log aggregation)
```

**Automation:**
- GitHub Actions for CI/CD
- Fastlane for app store deployment
- Automated versioning and changelogs
- Monitoring and alerting

---

## 🤖 ai/ - AI Orchestration System

The brain that coordinates AI agents and enforces quality.

```
ai/
├── policies.md                ← AI Behavior Constraints
│   - Code quality standards
│   - Security policies
│   - Testing requirements
│   - Performance policies
│   - Documentation standards
│   - Architecture rules
│   - When to block operations
│
├── hooks/                     ← Validation & Quality Gates (Phase 2)
│   ├── user_prompt_submit.py  (Validate input, inject context)
│   ├── prd_validator.py       (Ensure PRD completeness)
│   ├── pre_tool_use.py        (Block dangerous operations)
│   ├── post_tool_use.py       (Validate results, run tests)
│   ├── flutter_performance_guard.py (Enforce performance budgets)
│   ├── security_scanner.py    (Scan for vulnerabilities)
│   ├── test_enforcer.py       (Verify test coverage)
│   ├── golden_test_runner.py  (Visual regression tests)
│   └── stop_validator.py      (Final quality gates)
│
├── agents/                    ← Specialized Sub-Agents (Phase 3)
│   ├── orchestrator.md        (Master coordinator - Claude Code)
│   ├── flutter_architect.md   (State management & architecture)
│   ├── flutter_widget_builder.md (UI implementation)
│   ├── backend_engineer.md    (API & business logic)
│   ├── platform_channel_engineer.md (Native iOS/Android)
│   ├── test_engineer.md       (Test suite creation)
│   └── mobile_chaos_agent.md  (Resilience testing)
│
├── prompts/                   ← Reusable Prompt Templates (Phase 5)
│   ├── flutter_state_management.md
│   ├── api_integration.md
│   ├── widget_patterns.md
│   ├── testing_patterns.md
│   └── platform_channel_patterns.md
│
├── patterns/                  ← Pattern Library (Phase 5)
│   ├── successful_patterns.md (What worked well)
│   ├── anti_patterns.md       (What to avoid)
│   └── optimization_patterns.md (Performance tips)
│
└── training/                  ← Learning Data (Phase 5+)
    ├── prompt_history.json    (All user prompts)
    ├── execution_metrics.json (Time, coverage, quality)
    ├── successful_builds.json (Features built successfully)
    ├── failed_attempts.json   (What failed & lessons)
    └── agent_performance.json (Agent effectiveness)
```

**System Design:**
- Hooks enforce quality at every step
- Agents execute specialized tasks in parallel
- Patterns enable faster, better implementations
- Training data drives continuous improvement

---

## 🔄 Information Flow

```
Developer Updates product/
        ↓
Hooks validate PRD completeness
        ↓
Claude Code (Orchestrator) analyzes requirements
        ↓
Delegates to 7 specialized agents (parallel execution)
        ↓
Each agent generates code in their domain
        ↓
Hooks validate output (security, performance, tests)
        ↓
All agents complete
        ↓
Claude Code synthesizes results
        ↓
Developer reviews generated code
        ↓
Human approves or requests refinements
        ↓
Merge to main, deploy to production
        ↓
Metrics updated, patterns documented
```

---

## 📊 File Counts by Phase

| Phase | Status | Folders | Files | Documentation |
|-------|--------|---------|-------|----------------|
| **Phase 1** | ✅ Done | 50+ | All structured | 45,000+ words |
| **Phase 2** | ⏳ Next | - | +9 hook files | Detailed specs |
| **Phase 3** | - | - | +7 agent files | Agent guides |
| **Phase 4** | - | - | +4 more hooks | Advanced rules |
| **Phase 5** | - | - | +5 pattern files | Pattern library |
| **Phase 6** | - | - | +1 video | Complete |

---

## 🎯 How to Navigate

### I Want to...

**Define a new feature**
→ Edit `product/prd.md`

**Specify user flows**
→ Edit `product/user_flows.md`

**Create UI design system**
→ Edit `product/ui_kit.md`

**Set performance targets**
→ Edit `product/performance_budget.md`

**Implement a feature**
→ Read `HOW_IT_WORKS.md` → Submit to Claude Code

**Add business logic**
→ Edit `backend/domain/use_cases/`

**Build UI components**
→ Edit `mobile/lib/features/*/widgets/`

**Write tests**
→ Add to `mobile/test/` folder

**Deploy the app**
→ Update `infra/ci/` and `infra/release/`

**Understand the system**
→ Read `CONCEPT.md` and `HOW_IT_WORKS.md`

---

## ✅ Verification

To verify the complete structure:

```bash
# Check root documentation
ls -la *.md                    # Should show 6 files

# Check product templates
ls -la product/*.md            # Should show 6 files

# Check folder structure
ls -la mobile/lib/             # Should have app, features, state, design_system, platform
ls -la backend/                # Should have api, domain, persistence, contracts, tests
ls -la infra/                  # Should have ci, environments, release, monitoring
ls -la ai/                     # Should have hooks, agents, prompts, patterns, training, policies.md
```

All should exist and be properly structured.

---

## 📖 Where to Start

1. **New to the project?** Read `README.md`
2. **Want the philosophy?** Read `CONCEPT.md`
3. **Need technical details?** Read `HOW_IT_WORKS.md`
4. **Ready to build?** Read `QUICKSTART.md`
5. **Writing a feature?** Edit `product/prd.md`
6. **Implementing?** Submit to Claude Code (HOW_IT_WORKS.md workflow)

---

**Repository initialized:** January 13, 2026  
**Phase 1:** Complete ✅  
**Ready for:** Phase 2+ Implementation


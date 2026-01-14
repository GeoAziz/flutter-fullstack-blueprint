# AI Flutter Full-Stack Blueprint

**The production-grade repository template for AI-supervised development of Flutter mobile applications.**

> **The Fundamental Rule: Humans define WHAT to build. AI determines HOW to build it.**

## 🎯 What Is This?

This is a complete blueprint for building Flutter mobile applications (Android + iOS) with backend services, testing infrastructure, and deployment automation—all orchestrated by AI under strict human supervision.

The philosophy is simple: humans edit the `product/` folder to define requirements. Everything else—implementation, testing, optimization, deployment—is generated and maintained by Claude AI according to those requirements.

## 🔄 Human-AI Collaboration Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     DEVELOPER (Human)                            │
│         Edits: product/ folder (PRD, User Flows, Design)        │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                    Submits to Claude Code
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│              ORCHESTRATOR (Claude Code)                          │
│  Reads product requirements → Delegates to specialized agents    │
└──────────────────────────┬──────────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
   ┌─────────────┐  ┌──────────────┐  ┌──────────────┐
   │   Flutter   │  │   Backend    │  │  Platform    │
   │ Architect   │  │   Engineer   │  │  Engineer    │
   └─────────────┘  └──────────────┘  └──────────────┘
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
   ┌─────────────┐  ┌──────────────┐  ┌──────────────┐
   │   Widget    │  │   Test       │  │   Mobile     │
   │   Builder   │  │   Engineer   │  │   Chaos      │
   └─────────────┘  └──────────────┘  └──────────────┘
                           │
                    Parallel Execution
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│              VALIDATION HOOKS (Enforcement Layer)               │
│  • Security Scanning  • Performance Guards  • Test Coverage      │
│  • Code Quality       • Golden Tests        • PRD Compliance     │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│              DEVELOPER (Human) - Review Phase                    │
│         Review code → Approve merge or request changes          │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                    ✅ Feature Shipped
```

## ⚡ Quick Start (5 Steps)

### Prerequisites
- Flutter SDK (3.16+)
- Dart SDK (3.2+)
- Xcode (macOS) or Android Studio
- Claude Code extension in VS Code
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-flutter-fullstack-blueprint.git
cd ai-flutter-fullstack-blueprint
```

### 2. Set Up the Flutter Project
```bash
cd mobile
flutter pub get
cd ..
```

### 3. Create Your First PRD
Edit `product/prd.md` to define your application's features:
- Problem statement
- User personas
- Core features with acceptance criteria
- Technical constraints

### 4. Trigger AI Implementation
In VS Code with Claude Code:
```
@claude I want to implement the authentication feature from the PRD
```

Claude will:
- Analyze your PRD
- Delegate to specialized agents
- Generate production-ready code
- Run tests and validation
- Present results for review

### 5. Review & Merge
- Review the generated code
- Approve changes
- Merge to your branch

**Total time: ~30 minutes from clone to running feature.**

## 📁 Repository Structure

```
ai-flutter-fullstack-blueprint/
├── product/                 ← ⭐ HUMANS ONLY: Define what to build
│   ├── prd.md              (Product requirements)
│   ├── user_flows.md       (User journeys)
│   ├── ui_kit.md           (Design system)
│   ├── constraints.md      (Technical limits)
│   ├── non_goals.md        (What we won't build)
│   └── performance_budget.md (Measurable targets)
│
├── mobile/                  ← AI-maintained Flutter app
│   ├── lib/
│   │   ├── app/            (App config & routing)
│   │   ├── features/       (Feature modules)
│   │   ├── state/          (Global state management)
│   │   ├── design_system/  (UI kit implementation)
│   │   └── platform/       (Native iOS/Android)
│   └── test/               (Comprehensive tests)
│
├── backend/                 ← AI-maintained APIs & services
│   ├── api/                (HTTP endpoints)
│   ├── domain/             (Business logic)
│   ├── persistence/        (Database)
│   └── contracts/          (API specifications)
│
├── infra/                   ← AI-maintained deployment & monitoring
│   ├── ci/                 (GitHub Actions workflows)
│   ├── environments/       (Env configurations)
│   ├── release/            (App store distribution)
│   └── monitoring/         (Analytics & observability)
│
└── ai/                      ← The AI orchestration system
    ├── hooks/              (Validation & quality gates)
    ├── agents/             (Specialized sub-agents)
    ├── prompts/            (Reusable prompt templates)
    ├── patterns/           (Successful patterns)
    ├── policies.md         (AI behavior policies)
    └── training/           (Learning logs & metrics)
```

## 🤖 Core Philosophy

### Why This Matters
In 2026, the bottleneck in software development is **not** writing code—it's making the *right* decisions about what to build and how to structure it. This blueprint inverts the problem:

1. **Humans decide WHAT** — Product vision, user needs, requirements, constraints
2. **AI executes HOW** — Architecture, implementation, optimization, testing

This separation creates:
- Clear ownership boundaries
- Reduced cognitive load (90% time on product, 10% on implementation)
- Consistent, production-ready code
- Faster iteration cycles
- Easier team onboarding

### Opinionated Architecture
Every decision is pre-made and documented:
- **State Management:** Riverpod (compile-time safe, testable, scales well)
- **Code Organization:** Feature-based (clear ownership, easier extraction)
- **Testing Strategy:** Comprehensive (unit + widget + integration + golden tests)
- **Backend Pattern:** Clean architecture (domain → use cases → repositories)
- **Deployment:** Automated with safeguards (CI/CD, performance budgets, security scanning)

## 📚 Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [README.md](README.md) | This file—overview and quickstart | 5 min |
| [CONCEPT.md](CONCEPT.md) | Why this architecture matters | 15 min |
| [HOW_IT_WORKS.md](HOW_IT_WORKS.md) | Technical walkthrough of the system | 20 min |
| [QUICKSTART.md](QUICKSTART.md) | Detailed setup guide | 10 min |

## 🎓 Key Concepts

### The Product Folder
Only humans edit files here. Everything else is AI-generated.

- **prd.md** — The master product requirements (PRD-driven development)
- **user_flows.md** — Step-by-step user journeys through the app
- **ui_kit.md** — Visual design system and component specifications
- **constraints.md** — Technical and business constraints that limit choices
- **non_goals.md** — Explicitly what we won't build (prevents scope creep)
- **performance_budget.md** — Measurable performance targets

Update any file → Hooks validate → Claude processes → Tests run → You review

### The Orchestrator
Claude Code reads your product requirements and delegates specialized tasks:

- **Flutter Architect** — Designs state management and navigation
- **Widget Builder** — Implements UI following design system
- **Backend Engineer** — Creates APIs and business logic
- **Platform Engineer** — Implements native iOS/Android features
- **Test Engineer** — Writes comprehensive test suites
- **Mobile Chaos Agent** — Tests resilience under adverse conditions

All agents work in parallel. Hooks enforce quality gates. You review the results.

### Quality Gates (Hooks)
Automated validation runs at every step:

1. **PRD Validation** — Ensure product requirements are complete
2. **Security Scanning** — Detect secrets and vulnerabilities
3. **Performance Guards** — Enforce app size and startup time budgets
4. **Test Coverage** — Block merges without adequate tests
5. **Golden Tests** — Catch unintended UI changes
6. **Code Quality** — Enforce linting and formatting

## ✨ Success Criteria

### For Developers
✅ Clone and run within 30 minutes  
✅ Know exactly where to edit (product/ folder)  
✅ Get consistent, production-ready code  
✅ Spend 90% of time on product decisions  

### For the AI System
✅ Generate tested, documented code  
✅ Meet all performance budgets  
✅ Achieve 80%+ test coverage  
✅ Zero security vulnerabilities  
✅ Follow all architectural patterns  

### For Your Product
✅ Features align with PRD requirements  
✅ User flows work as designed  
✅ UI matches design system  
✅ Performance meets targets  
✅ Zero scope creep  

## 🚀 What You Can Build

This blueprint supports a wide range of applications:

- **Social Networks** — Real-time messaging, user discovery, content feeds
- **Fintech Apps** — Secure transactions, biometric auth, offline support
- **Healthcare Apps** — HIPAA compliance, offline data, platform channels
- **E-commerce** — Complex product catalogs, payment integration, notifications
- **Productivity Tools** — Offline-first, state sync, rich editing

See `CONCEPT.md` for examples and trade-offs.

## 📊 Metrics & Reporting

The system automatically tracks:
- Lines of code generated per feature
- Test coverage achieved (target: >80%)
- Build times and performance metrics
- Agent coordination efficiency
- Human review cycles required

These metrics help you understand the cost-benefit of each feature and identify optimization opportunities.

## 🛠️ Contributing

This blueprint is **self-improving**. As you build features:

1. Successful patterns get logged to `ai/patterns/successful_patterns.md`
2. Failed attempts get analyzed to `ai/patterns/anti_patterns.md`
3. Metrics accumulate to help the system learn
4. Documentation improves with real-world feedback

## 📖 License

[MIT License](LICENSE)

## 🤝 Support

Questions? Check these resources:

1. **[CONCEPT.md](CONCEPT.md)** — Understand why things are designed this way
2. **[HOW_IT_WORKS.md](HOW_IT_WORKS.md)** — Deep dive into the technical system
3. **[QUICKSTART.md](QUICKSTART.md)** — Step-by-step guide for first feature
4. **[product/prd.md](product/prd.md)** — Your PRD template

---

**Built with 2026-grade engineering standards.**  
*Humans decide what. AI does how. Code quality guaranteed.*

# QUICKSTART: From Zero to Running Feature in 30 Minutes

This guide takes you from a fresh clone to building your first feature using the AI Flutter Full-Stack Blueprint.

## ⏱️ Total Time: ~30 minutes
- Setup: 5 minutes
- Creating your first PRD: 10 minutes
- AI implementation: 8 minutes
- Review & merge: 7 minutes

## 📋 Prerequisites

Before starting, make sure you have:

### Software
- [ ] **Flutter SDK 3.16+** — [Install here](https://flutter.dev/docs/get-started/install)
- [ ] **Dart SDK 3.2+** — Comes with Flutter
- [ ] **Git** — [Install here](https://git-scm.com)
- [ ] **VS Code** — [Install here](https://code.visualstudio.com)
- [ ] **Claude Code Extension** — Install in VS Code (search "Claude")

### For iOS Development (macOS only)
- [ ] **Xcode 14+** — Install from App Store or [developer.apple.com](https://developer.apple.com)
- [ ] **CocoaPods** — Run: `sudo gem install cocoapods`

### For Android Development
- [ ] **Android Studio** — [Install here](https://developer.android.com/studio)
- [ ] **Android SDK 28+** — Configure via Android Studio
- [ ] **Android emulator or physical device**

### Verify Installation
```bash
flutter --version
dart --version
git --version
```

All should show version numbers.

## 🚀 Step 1: Clone & Setup (5 minutes)

### Clone the Repository
```bash
git clone https://github.com/yourusername/ai-flutter-fullstack-blueprint.git
cd ai-flutter-fullstack-blueprint
```

### Initialize Git & Create Feature Branch
```bash
git config user.email "your@email.com"
git config user.name "Your Name"
git checkout -b feature/your-first-feature
```

### Set Up Flutter Project
```bash
cd mobile
flutter pub get
cd ..
```

If you get errors:
- **"Flutter SDK not found"** → Run `flutter doctor` to fix issues
- **"Pub get failed"** → Run `flutter pub cache clean && flutter pub get`
- **"CocoaPods error"** → Run `cd ios && pod install && cd ..`

### Verify Setup
```bash
flutter doctor
```

You should see:
```
✓ Flutter
✓ Dart
✓ Android SDK
✓ Xcode (macOS only)
✓ VS Code
```

Yellow warnings are OK. Red errors need fixing.

## 📝 Step 2: Create Your First PRD (10 minutes)

The PRD (Product Requirements Document) is where you define what to build. AI will implement it.

### Open the PRD Template
Edit: `product/prd.md`

### Write Your First Feature PRD

Use this template. Don't overthink it—clarity is more important than perfection.

```markdown
# Product Requirements Document

## Feature Name
**User Counter App** (simple feature for learning)

## Problem Statement
Users want a way to increment and decrement a counter, with the count persisting even after closing the app.

## User Personas
- **Casual User** — Wants to easily tap to increment/decrement
- **Technical User** — Wants to understand how the state persists

## Success Metrics
- User can increment counter with a single tap
- User can decrement counter with a single tap
- Counter persists after app is closed and reopened
- App loads in < 2 seconds

## Core Features

### P0: Basic Counter
- Display current counter value
- Button to increment (+1)
- Button to decrement (-1)
- **Acceptance Criteria:**
  - [ ] Counter displays correctly
  - [ ] Tapping + increments by 1
  - [ ] Tapping - decrements by 1
  - [ ] Counter starts at 0

### P1: Persistence
- Save counter to local storage
- Load counter on app start
- **Acceptance Criteria:**
  - [ ] Counter is saved to device
  - [ ] Counter persists after app restart
  - [ ] No network needed

## Constraints
- **Platform:** iOS 14+, Android 28+
- **Performance:** App loads in < 2 seconds
- **Offline:** Must work without internet
- **Storage:** Use local file storage, not database (keep it simple)

## Non-Goals
- Cloud sync (save it locally only)
- Different counters (one global counter)
- Animation effects (keep UI simple)

## User Flows

### Primary Flow: Increment Counter
1. User taps "+" button
2. Counter increments by 1
3. New value is displayed immediately
4. Value is saved to device

### Alternative Flow: Decrement Counter
1. User taps "-" button
2. Counter decrements by 1
3. New value is displayed immediately
4. Value is saved to device

## Design Requirements
- Use Material 3 design
- Large, easy-to-tap buttons
- Display counter value prominently
- Simple, clean UI

## Execution Metrics (Auto-Updated)
Will be filled in automatically by Claude after implementation.
```

### Save the PRD
```bash
git add product/prd.md
git commit -m "docs: add counter feature PRD"
```

**Why this works:** The PRD defines exactly what to build. AI doesn't have to guess.

## 🤖 Step 3: Trigger AI Implementation (8 minutes)

### Open Claude Code in VS Code

Press: `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows)  
Type: `Claude: Open Claude Code`  
Press: Enter

### Send the Implementation Prompt

In the Claude Code window, type:

```
I want to implement the User Counter feature from product/prd.md.

Please:
1. Design state management for the counter using Riverpod
2. Create a counter screen with + and - buttons
3. Implement persistence using local file storage
4. Create comprehensive tests (unit, widget, integration)
5. Create chaos tests to verify resilience
6. Ensure all quality gates pass before finishing

The counter should display prominently and be easy to tap.
```

### What Happens Next

Claude Code will:

1. **Read your PRD** ✅
2. **Decompose the tasks** ✅
3. **Delegate to specialized agents** ✅
   - Flutter Architect: State management design
   - Widget Builder: Create UI
   - Test Engineer: Write tests
   - Chaos Agent: Test resilience
4. **Execute in parallel** ✅
5. **Run quality gates** ✅
6. **Present results** ✅

**Wait for the summary.** You'll see something like:

```
✅ COUNTER FEATURE IMPLEMENTATION COMPLETE

Generated Files: 8
├── Providers: counter_provider.dart
├── Screens: counter_screen.dart
├── Models: counter_model.dart
├── Tests: 3 test files
└── Storage: local_storage_service.dart

Code Statistics:
├── Lines generated: 450
├── Test coverage: 88%
├── Build time: 38 seconds
└── All quality gates: PASSED ✅

Ready for review!
```

## 👀 Step 4: Review Generated Code (10 minutes)

### Look at the Generated Files

The AI created files in:
- `mobile/lib/features/counter/` — New counter feature

Open and review:

1. **counter_provider.dart** — State management
   - ✅ Uses Riverpod (as specified)
   - ✅ Has increment/decrement methods
   - ✅ Loads/saves counter to device

2. **counter_screen.dart** — UI
   - ✅ Displays counter value prominently
   - ✅ Has + and - buttons
   - ✅ Shows loading state while initializing

3. **local_storage_service.dart** — Persistence
   - ✅ Saves counter to local file
   - ✅ Loads counter on startup
   - ✅ Handles missing file (starts at 0)

4. **Test files** — Comprehensive tests
   - ✅ Unit tests for counter logic
   - ✅ Widget tests for UI
   - ✅ Integration tests for persistence
   - ✅ 88% test coverage

### Check for Issues

```bash
cd mobile
flutter analyze
```

You should see:
```
No issues found!
```

If there are errors, note them. (Claude may have missed something.)

### Run the Tests

```bash
cd mobile
flutter test
```

You should see:
```
================================
All tests passed!
================================
```

## ✅ Step 5: Approve & Merge (7 minutes)

### Approve the Implementation

Tell Claude Code you approve:

```
The implementation looks great! I approve. Please block me from making changes and let me know when everything is ready to merge.
```

Claude will verify:
- ✅ All tests passing
- ✅ No linting errors
- ✅ Performance budgets met
- ✅ Security clean
- ✅ Code formatted

### Merge to Main Branch

```bash
# Commit the generated code
git add .
git commit -m "feat: implement user counter feature

- Counter displays with +/- buttons
- Persists to local storage
- Full test coverage (88%)
- All quality gates passing"

# Push and create PR (or merge directly if you're solo)
git push origin feature/your-first-feature
```

### Verify on Device (Optional)

If you want to test on an actual device:

```bash
# Start emulator
flutter emulators --launch <emulator_id>

# Or connect physical device and run:
flutter run
```

The app should show a counter starting at 0. Tap + and - to see it work.

## 📊 What You Just Did

You:
1. ✅ Set up the Flutter project
2. ✅ Wrote a product requirements document
3. ✅ Submitted to Claude AI
4. ✅ Got back production-ready code with tests
5. ✅ Reviewed and approved
6. ✅ Merged to production

**Total time: ~30 minutes**  
**Code quality: Production-ready**  
**Human time spent on product: 15 minutes**  
**Human time spent on implementation: 0 minutes**

## 🎓 Common First-Time Issues & Solutions

### Issue: "Flutter project not recognized"
**Solution:**
```bash
cd mobile
flutter pub get
cd ..
```

### Issue: "Claude Code shows errors but tests pass"
**Solution:** Those are usually false positives. If tests pass, code is good.

### Issue: "Can't run on device"
**Solution:** 
```bash
flutter devices  # See available devices
flutter run -d <device_id>  # Run on specific device
```

### Issue: "Tests are failing"
**Solution:** Check the test error messages. Usually fixable with:
```bash
flutter pub get
flutter clean
flutter test
```

### Issue: "App won't build"
**Solution:** Run:
```bash
flutter clean
flutter pub get
flutter doctor
```

Address any issues flutter doctor finds.

## 🚀 Next Steps

Now that you've built one feature, try:

1. **Add to Your Counter**
   - Update `product/prd.md` with new features
   - Ask Claude: "Add a reset button and a count display"
   - Get new code, review, merge

2. **Build a Different Feature**
   - Create a Todo app
   - Create a Note app
   - Create a Settings page

3. **Learn the System Deeper**
   - Read `HOW_IT_WORKS.md` — Understand the full architecture
   - Read `CONCEPT.md` — Why this approach matters
   - Check `ai/patterns/successful_patterns.md` — Learn proven patterns

4. **Configure for Your App**
   - Update `product/constraints.md` with your performance budgets
   - Update `product/ui_kit.md` with your design system
   - Update `product/non_goals.md` with what you won't build

## 💡 Tips for Success

### Tip 1: Write Clear PRDs
The better your PRD, the better the AI implementation.

**Bad PRD:** "User login"  
**Good PRD:** "Users authenticate with email/password. Credentials are validated. Token stored securely. Rate limit: 5 failed attempts per minute."

### Tip 2: Be Specific About Constraints
Don't say "fast". Say "< 2 second startup".  
Don't say "secure". Say "no passwords stored locally, use Keychain/Keystore".

### Tip 3: Review Code Even Though AI Generated It
- Check error handling looks right
- Check test coverage makes sense
- Check naming is clear
- Check you agree with architecture choices

### Tip 4: Use the Training Data
Check `ai/training/` to see:
- What prompts work well
- What patterns have been successful
- What failed attempts revealed
- Metrics from previous builds

### Tip 5: Iterate Quickly
- Build feature v1 (minimal, simple)
- Review & merge
- Gather feedback
- Update PRD for v2
- Repeat

Don't try to build everything at once.

## 📚 Documentation Map

| Document | Purpose | Read When |
|----------|---------|-----------|
| [README.md](../README.md) | Overview | First time |
| **QUICKSTART.md** | This file—setup guide | Right now |
| [CONCEPT.md](../CONCEPT.md) | Why this works | Curious about philosophy |
| [HOW_IT_WORKS.md](../HOW_IT_WORKS.md) | Technical details | Want to understand system |
| [product/prd.md](../product/prd.md) | Your feature template | When writing features |

## 🎉 You're Ready!

You've:
- ✅ Set up the development environment
- ✅ Understood the human-AI boundary
- ✅ Built your first feature with AI
- ✅ Reviewed and merged production code

The system is now ready for you to build real features. 

**Remember: Humans define WHAT. AI does HOW.**

Go build something amazing! 🚀

---

**Questions?** Check the troubleshooting section or re-read the relevant documentation.

**Feedback?** Update this quickstart as you discover issues.

**Ready for advanced usage?** Read [HOW_IT_WORKS.md](../HOW_IT_WORKS.md) for the full technical specification.

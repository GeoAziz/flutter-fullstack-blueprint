# Product Requirements Document (PRD) Template

> **CRITICAL: This is the SINGLE SOURCE OF TRUTH for what to build.**  
> Humans define WHAT. AI implements HOW.

## Problem Statement

### What problem are we solving?
[Describe the user problem clearly. Why does this matter?]

### Who is affected?
[Who experiences this problem? How often?]

### What happens if we don't solve it?
[What's the consequence of inaction?]

## User Personas

### Persona 1: [Name]
- **Background:** [Who are they?]
- **Needs:** [What do they need from this feature?]
- **Pain Points:** [What frustrates them?]
- **Technical Level:** [Expert / Intermediate / Beginner]
- **Primary Device:** [iPhone / Android / Tablet]

### Persona 2: [Name]
[Repeat structure]

## Success Metrics

### How do we measure if this is working?

| Metric | Target | How We Measure |
|--------|--------|----------------|
| [Metric Name] | [Specific Number] | [How we track it] |
| Example: Session completion | 85% | Analytics event tracking |
| Example: Feature adoption | 60% of users | App analytics |
| Example: Performance | < 2 seconds | Timing middleware |

**Note:** Metrics must be:
- ✅ Measurable (specific numbers, not vague)
- ✅ Achievable (realistic targets)
- ✅ Trackable (you can measure them)
- ✅ Time-bound (within what timeframe?)

## Core Features

### Priority P0: [Feature Name - MUST HAVE]

**Description:** [What does this feature do?]

**Acceptance Criteria:**
- [ ] [User can do X]
- [ ] [System displays Y]
- [ ] [Data persists Z]
- [ ] [Error case: what happens if A fails?]

**Dependencies:** [Does this require other features first?]

---

### Priority P1: [Feature Name - SHOULD HAVE]

[Repeat same structure as P0]

---

### Priority P2: [Feature Name - NICE TO HAVE]

[Repeat same structure as P0]

## Technical Constraints

### Platform Requirements
- **Minimum iOS Version:** [e.g., iOS 14+]
- **Minimum Android API Level:** [e.g., API 28+]
- **Required Device Capabilities:** [Camera / Biometric / GPS / Bluetooth / etc.]
- **App Store Requirements:** [Any app store restrictions?]

### Performance Constraints
- **Maximum App Bundle Size:** [e.g., 25 MB download, 50 MB installed]
- **Cold Start Time:** [e.g., < 3 seconds]
- **Warm Start Time:** [e.g., < 1 second]
- **Target Frame Rate:** [e.g., 60 FPS]
- **Maximum Memory Usage:** [e.g., < 150 MB]
- **Battery Impact:** [e.g., < 5% drain per hour of active use]

### Security & Privacy Constraints
- **Data Encryption:** [What data? How? Where?]
- **Authentication Method:** [Password / Biometric / OAuth / etc.]
- **Authorization Model:** [Who can access what?]
- **PII Handling:** [How do we handle personal information?]
- **Compliance:** [GDPR / HIPAA / CCPA / etc.]
- **Sensitive Data Storage:** [Use secure storage only, never hardcode]

### Offline Capability
- **Must work offline:** [Yes / No / Partial]
- **If partial, what requires network:** [List specific features]
- **Sync behavior:** [How does data sync when back online?]

### Integration Requirements
- **Third-party APIs:** [List any required integrations]
- **Webhooks needed:** [Yes / No]
- **Rate limits:** [Any constraints?]
- **Authentication:** [How do we authenticate with external services?]

## Non-Goals

### What We Will NOT Build

**Feature:** [Name something we explicitly won't build]
- **Why:** [Why are we not building this?]
- **Impact:** [What problem does this solve by NOT building it?]
- **Alternative:** [If users need this, what should they do?]
- **Future Consideration:** [v1 / v2 / Later / Never]

---

### Example Non-Goals:

**Feature:** Tablet support
- **Why:** Extra complexity, limited user base on tablets
- **Impact:** Faster shipping for phone-only MVP
- **Alternative:** Web app for tablet users (future)
- **Future Consideration:** v2 (after phone launch successful)

**Feature:** Offline video streaming
- **Why:** Massive complexity, storage constraints
- **Impact:** Focus on core features first
- **Alternative:** Stream while online, cache metadata
- **Future Consideration:** v3 (only if user demand justifies)

## User Flows

### Primary Flow: [Flow Name]
1. User [action]
2. System [response]
3. User [action]
4. System [response]
...until goal achieved

**Success Criteria:** User has [completed what?]

**Edge Cases:**
- Network failure → [what should happen?]
- Permission denied → [what should happen?]
- Invalid input → [what should happen?]
- Device background → [what should happen?]

---

### Alternative Flows: [Name]

[Describe other critical user flows]

## Design Requirements

### Color Palette
- **Primary:** [Hex Code] - [When used?]
- **Secondary:** [Hex Code]
- **Semantic Success:** [Hex Code]
- **Semantic Error:** [Hex Code]
- **Semantic Warning:** [Hex Code]
- **Semantic Info:** [Hex Code]

### Typography
- **Display (large headlines):** [Font / Size / Weight]
- **Headline (section headers):** [Font / Size / Weight]
- **Title (medium emphasis):** [Font / Size / Weight]
- **Body (main text):** [Font / Size / Weight]
- **Caption (small text):** [Font / Size / Weight]

### Component Requirements
- **Buttons:** [Size, colors, states required]
- **Input Fields:** [Required for text entry?]
- **Cards:** [Layout and styling]
- **Dialogs:** [Alert dialog required?]
- **Navigation:** [Top tab bar / bottom tab bar / drawer?]

### Responsive Breakpoints
- **Mobile:** [0-599px]
- **Tablet:** [600px-1199px]
- **Desktop:** [1200px+]

### Special Requirements
- **Animations:** [Micro-interactions needed?]
- **Accessibility:** [Screen reader support? Dark mode?]
- **Right-to-Left (RTL):** [Support Arabic/Hebrew?]

## Execution Metrics (Auto-Updated by AI)

| Metric | Value | Status |
|--------|-------|--------|
| Implementation Time | [Auto-filled] | ✅ |
| Lines of Code Generated | [Auto-filled] | ✅ |
| Test Coverage | [Auto-filled] | ✅ |
| Build Time | [Auto-filled] | ✅ |
| App Size Impact | [Auto-filled] | ✅ |
| Security Issues | [Auto-filled] | ✅ |
| Human Review Cycles | [Auto-filled] | ✅ |
| Performance Regressions | [Auto-filled] | ✅ |

---

## How to Use This Template

### For Feature Writers:

1. **Copy this entire file**
2. **Replace all [bracketed sections]** with your specific requirements
3. **Be concrete, not vague**
   - Bad: "Fast performance"
   - Good: "< 2 second startup time on iPhone 12"
4. **Define acceptance criteria clearly**
   - These are how we know the feature is done
5. **Be honest about constraints**
   - Helps AI make better decisions

### For AI (Claude Code):

This PRD is your specification. Every decision should map back to:
- ✅ What the PRD requires
- ✅ What the PRD forbids (non-goals)
- ✅ The constraints listed
- ✅ The user flows described

If something conflicts with the PRD, raise it for human review.

### Before Submitting to AI:

**Validation Checklist:**
- [ ] Problem statement is clear
- [ ] User personas are specific (not generic)
- [ ] Success metrics are measurable
- [ ] Features have acceptance criteria (not vague)
- [ ] Non-goals explain WHY we're not building something
- [ ] Constraints are specific (numbers, not adjectives)
- [ ] User flows are step-by-step
- [ ] Design requirements exist (link to ui_kit.md)

If all boxes checked → Ready for AI implementation
If any boxes unchecked → Fill in before submitting

---

## Related Documents

- **[user_flows.md](user_flows.md)** — Detailed user journey maps
- **[ui_kit.md](ui_kit.md)** — Design system specification
- **[constraints.md](constraints.md)** — Technical constraints reference
- **[non_goals.md](non_goals.md)** — Extended non-goals rationale
- **[performance_budget.md](performance_budget.md)** — Measurable performance targets

---

**Remember:** The better this PRD is written, the better the AI implementation will be. Invest time in clarity here → Save time in implementation.


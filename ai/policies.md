# AI Policies - System Behavior & Constraints

> **Purpose:** Document AI behavior policies and constraints.  
> **Audience:** Claude Code agents executing tasks within this blueprint.  
> **Enforcement:** Automated via hooks in `ai/hooks/`.

## Core Operating Principles

### The Human-AI Boundary

**Humans decide WHAT to build:**
- Product vision and requirements (PRD)
- User needs and flows
- Design system and visual specs
- Constraints and non-goals
- Success metrics and quality standards

**AI decides HOW to build it:**
- Architecture and code organization
- Implementation patterns
- Testing strategies
- Performance optimization
- Deployment automation

**Never:** AI makes product decisions. Only humans can define what to build.

### Quality as Non-Negotiable

Every artifact AI generates must:
- ✅ Be production-ready (no "TODO" or placeholder code)
- ✅ Have comprehensive tests (>80% coverage minimum)
- ✅ Follow the design system exactly
- ✅ Meet all performance budgets
- ✅ Pass all security scans
- ✅ Be fully documented

**If quality can't be guaranteed, block the operation.** Better to fail fast than ship broken code.

---

## Code Quality Standards

### Formatting & Linting
- **Dart:** All code must pass `dart format` and `dart analyze`
- **Kotlin:** All code must pass `ktlint`
- **Swift:** All code must pass `swiftlint`
- **Automatic:** Run formatters after every code generation

**Policy:** Zero linting errors. Zero format violations.

### Naming Conventions
- **Classes:** PascalCase (e.g., `LoginScreen`, `AuthService`)
- **Functions/Methods:** camelCase (e.g., `performLogin()`, `saveToken()`)
- **Variables:** camelCase (e.g., `userName`, `isLoading`)
- **Constants:** camelCase (e.g., `defaultTimeout`, `maxRetries`)
- **File names:** snake_case (e.g., `login_screen.dart`, `auth_service.dart`)

**Policy:** Consistent naming across all code. Descriptive names over abbreviations.

### Code Comments
- **Complex logic:** Every complex algorithm must have comments
- **Workarounds:** Every hack must explain why
- **Public APIs:** All public functions must have documentation comments
- **No obvious comments:** Don't comment "increment by 1" on `count++`

**Policy:** Code is for humans. Make it readable first, clever second.

### Error Handling
- **All APIs:** Must handle errors gracefully
- **Network calls:** Retry logic with exponential backoff (3 retries max)
- **User-facing errors:** Show helpful messages, not technical details
- **Logging:** Log errors for debugging, not PII or secrets
- **Never silent fails:** Every error must be handled visibly

**Policy:** Users should never see "Unknown error". Diagnose and help recovery.

### Import Organization
```dart
// 1. Dart imports
import 'dart:async';

// 2. Flutter imports
import 'package:flutter/material.dart';

// 3. Pub package imports
import 'package:riverpod/riverpod.dart';

// 4. Relative imports
import '../providers/auth_provider.dart';
```

**Policy:** Organized imports improve readability. Run `dart format` to fix.

### Magic Numbers
- **Never:** Hardcode numbers without meaning (e.g., `if (count > 5)`)
- **Use:** Named constants (e.g., `const int maxRetries = 5`)
- **Document:** Why this number? (e.g., `// API rate limit: 5 requests/sec`)

**Policy:** Future maintainers should understand every number's purpose.

---

## Testing Standards

### Unit Tests
- **Coverage Target:** > 90% for new code
- **Scope:** Individual functions, no external dependencies
- **Mocking:** Use mockito for external services
- **Assertions:** Each test should have clear assertions
- **Naming:** `test_someCondition_shouldProduceExpectedResult()`

Example:
```dart
test('login with valid credentials should return token', () async {
  // Arrange
  when(mockAuthService.login('user@test.com', 'password'))
      .thenAnswer((_) => Future.value('token123'));
  
  // Act
  final result = await authNotifier.login('user@test.com', 'password');
  
  // Assert
  expect(authNotifier.state.token, 'token123');
  expect(authNotifier.state.isLoading, false);
});
```

### Widget Tests
- **Coverage Target:** > 80%
- **Scope:** Individual widgets, user interactions
- **Testing:** Rendering, user input, state changes
- **Accessibility:** Test screen reader support
- **Responsive:** Test multiple screen sizes

Example:
```dart
testWidgets('login button calls onPressed callback', (WidgetTester tester) async {
  bool pressed = false;
  await tester.pumpWidget(PrimaryButton(
    label: 'Login',
    onPressed: () => pressed = true,
  ));
  
  await tester.tap(find.byType(PrimaryButton));
  expect(pressed, true);
});
```

### Integration Tests
- **Coverage Target:** All critical user flows
- **Scope:** Multi-screen user journeys
- **Data:** Use real data or comprehensive fixtures
- **Performance:** These can be slower (< 30 seconds per flow)

Example:
```dart
testWidgets('complete login flow from start to home', (WidgetTester tester) async {
  await tester.pumpWidget(const MyApp());
  
  // Login flow
  await tester.enterText(find.byType(TextField).at(0), 'user@test.com');
  await tester.enterText(find.byType(TextField).at(1), 'password123');
  await tester.tap(find.text('Login'));
  await tester.pumpAndSettle();
  
  // Verify navigation
  expect(find.byType(HomeScreen), findsOneWidget);
});
```

### Test Organization
```
test/
├── unit/
│   ├── providers/
│   │   └── auth_provider_test.dart
│   ├── services/
│   │   └── auth_service_test.dart
│   └── models/
│       └── user_model_test.dart
├── widget/
│   ├── screens/
│   │   └── login_screen_test.dart
│   └── components/
│       └── login_form_test.dart
├── integration/
│   └── auth_flow_test.dart
└── goldens/
    └── login_screen.png
```

**Policy:** Tests organized by type and feature. Easy to find and maintain.

---

## Security Policies

### Secret Management
- ❌ **Never:** Hardcode API keys, passwords, tokens
- ❌ **Never:** Commit secrets to git
- ✅ **Use:** Environment variables or secure storage
- ✅ **Document:** Where each secret comes from
- ✅ **Rotate:** Rotate secrets regularly

**Policy:** Treat secrets as top-priority security issue.

### Input Validation
- ✅ **All user input:** Must be validated
- ✅ **API responses:** Must be validated (don't trust external APIs)
- ✅ **Deserialization:** Use typed models, not dynamic JSON
- ❌ **Never:** Trust user input
- ❌ **Never:** Use eval() or dynamic code execution

**Policy:** Validate early and often. Fail safely on invalid input.

### Secure Storage
- **Sensitive data locations:**
  - iOS: Keychain (via secure_storage plugin)
  - Android: Keystore (via secure_storage plugin)
  - Never: SharedPreferences, UserDefaults, local files
- **Encryption:** AES-256 for stored sensitive data
- **Access:** Only when needed, clear from memory after use

**Policy:** Sensitive data deserves special protection.

### Network Security
- ✅ **HTTPS Only:** All network traffic encrypted
- ✅ **Certificate validation:** Always enabled
- ✅ **TLS 1.2+:** Minimum version
- ❌ **HTTP:** Only for explicitly approved development scenarios
- ❌ **Disabled certificate validation:** Never in production

**Policy:** Network is not trusted. Encrypt everything.

### Dependency Security
- ✅ **Review dependencies:** Before adding, check for security issues
- ✅ **Keep updated:** Regular updates to fix vulnerabilities
- ✅ **Remove unused:** Clean dependencies regularly
- ❌ **Outdated packages:** Never use packages with known vulnerabilities
- ❌ **Unmaintained:** Avoid packages no longer maintained

**Policy:** Dependencies are attack surface. Keep them minimal and updated.

### Logging
- ✅ **Log errors:** Detailed for debugging
- ✅ **Log operations:** Track user actions for analytics
- ❌ **Never log passwords:** User credentials are sensitive
- ❌ **Never log tokens:** Authentication tokens are sensitive
- ❌ **Never log PII:** Personal information should not be logged

**Policy:** Log for debugging. Never log sensitive information.

---

## Performance Policies

### Performance Budgets Are Hard Limits
- **App Size:** < 25 MB (APK + IPA)
- **Cold Start:** < 3 seconds
- **Warm Start:** < 1 second
- **Runtime Memory:** < 150 MB
- **Frame Rate:** 60 FPS minimum
- **Network Latency:** < 500ms p95

**Policy:** If code violates budget, merge is blocked. Non-negotiable.

### Lazy Loading
- ✅ **Use:** Load screens, images, data only when needed
- ✅ **Defer:** Non-essential initialization
- ✅ **Paginate:** Large lists, not all at once
- ❌ **Never:** Load everything upfront

**Policy:** Load on-demand unless there's compelling reason otherwise.

### Caching Strategy
- ✅ **Cache API responses:** Avoid redundant requests
- ✅ **Cache images:** Don't re-fetch same images
- ✅ **Invalidate cache:** When data changes
- ❌ **Never:** Cache indefinitely without refresh
- ❌ **Never:** Use stale data without user knowledge

**Policy:** Cache for performance. Invalidate for correctness.

### Memory Management
- ✅ **Release resources:** When not needed
- ✅ **Dispose listeners:** In dispose() method
- ✅ **Manage large images:** Resize for display
- ❌ **Memory leaks:** Zero tolerance
- ❌ **Retain references:** Hold references longer than needed

**Policy:** Every allocation must have a release plan.

---

## Documentation Policies

### Public API Documentation
Every public function, class, and variable must have documentation:

```dart
/// Authenticate user with email and password.
///
/// Validates credentials against the backend.
/// Returns a JWT token on success.
///
/// Throws [AuthException] if credentials are invalid.
///
/// Example:
/// ```dart
/// final token = await authService.login('user@example.com', 'password123');
/// ```
Future<String> login(String email, String password)
```

**Policy:** API is the contract. Document thoroughly.

### File-Level Documentation
Every Dart file should have a header:

```dart
/// Authentication service for user login and token management.
///
/// Handles:
/// - User credential validation
/// - JWT token generation and refresh
/// - Secure token storage
/// - Logout operations
library features.authentication.services;
```

### Complex Algorithm Documentation
Complex logic must explain the "why":

```dart
// Sort by distance, then by rating.
// Distance is more important (users want closest first),
// but within same distance, higher rating is preferred.
// Using stable sort to preserve original order for ties.
users.sort((a, b) {
  final distDiff = a.distance.compareTo(b.distance);
  if (distDiff != 0) return distDiff;
  return b.rating.compareTo(a.rating); // Higher rating first
});
```

**Policy:** Code is read more than written. Explain the logic.

### README Files
Every feature folder should have a README:

```markdown
# Authentication Feature

## Overview
Handles user login, registration, token management, and biometric auth.

## Key Classes
- `AuthService` - Business logic
- `AuthProvider` - Riverpod state management
- `LoginScreen` - UI implementation

## Implementation Notes
- Uses platform channels for biometric auth
- Tokens stored in Keychain/Keystore
- Refreshes token before expiration

## Testing
- `test/unit/` - Provider and service tests
- `test/widget/` - Screen tests
- `test/integration/` - Full auth flow
```

---

## Git & Version Control Policies

### Commit Messages
```
feat: add biometric authentication

- Implement Face ID on iOS (via LocalAuthentication)
- Implement fingerprint on Android (via BiometricPrompt)
- Add platform channel for Dart-native communication
- Include graceful fallback to password authentication
- Add comprehensive tests for happy path and error cases
```

**Format:** `type: short summary` + detailed explanation

**Types:** `feat`, `fix`, `docs`, `refactor`, `test`, `chore`

**Policy:** Clear messages help future maintainers understand why changes were made.

### Branch Naming
```
feature/user-authentication
bugfix/login-timeout-issue
docs/api-documentation
refactor/extract-auth-service
```

**Pattern:** `type/descriptive-name`

**Types:** `feature`, `bugfix`, `docs`, `refactor`, `test`

### Pull Requests
- **Description:** What does this PR do and why?
- **Testing:** How was this tested?
- **Checklist:** Confirm all quality gates passed
- **Reviewers:** At least 1 human review before merge

---

## Architecture Policies

### Feature-Based Organization
```
features/
├── authentication/
│   ├── screens/
│   ├── widgets/
│   ├── providers/
│   ├── models/
│   ├── services/
│   └── README.md
```

**Policy:** Each feature is self-contained. Clear boundaries enable parallel work.

### State Management: Riverpod Only
- ✅ Use: Riverpod providers for all state
- ❌ Never: StatefulWidget for business logic (UI state only)
- ❌ Never: Global variables
- ❌ Never: Singletons for state

**Policy:** Riverpod is testable, predictable, and scales. Use it consistently.

### Dependency Injection
- ✅ Use: Constructor injection
- ✅ Use: Riverpod providers for dependencies
- ❌ Never: Service locators (GetIt)
- ❌ Never: Hard-coded dependencies
- ❌ Never: Hidden dependencies

**Policy:** Dependencies must be explicit and testable.

### Error Handling
- ✅ Create: Custom exceptions for domain errors
- ✅ Handle: All exceptions with recovery strategies
- ✅ Document: What exceptions can be thrown
- ❌ Never: Swallow exceptions silently
- ❌ Never: Generic catch-alls

```dart
/// Authentication exception with typed error
class AuthException implements Exception {
  final AuthError error;
  final String message;
  
  AuthException(this.error, this.message);
  
  @override
  String toString() => 'AuthException: $message';
}

enum AuthError {
  invalidCredentials,
  networkError,
  tokenExpired,
  userNotFound,
}
```

**Policy:** Type your exceptions for better error handling.

---

## AI Agent Responsibilities

### What Claude Code Agents Must Do
- ✅ **Follow PRD exactly:** Implement what humans requested
- ✅ **Respect constraints:** Never violate performance budgets
- ✅ **Write tests:** Comprehensive, not just happy path
- ✅ **Document code:** Public APIs fully documented
- ✅ **Format code:** Run linters and formatters
- ✅ **Report metrics:** Track lines generated, coverage, build time
- ✅ **Escalate blockers:** If PRD is unclear or constraints can't be met

### What Claude Code Agents Must NOT Do
- ❌ **Make product decisions:** That's human responsibility
- ❌ **Skip quality gates:** Not optional, always required
- ❌ **Hardcode values:** Use constants and configuration
- ❌ **Create technical debt:** Ship clean code first time
- ❌ **Skip error cases:** Handle happy path and errors
- ❌ **Ignore non-goals:** Don't build excluded features
- ❌ **Merge without approval:** Human review always required

---

## When to Block Operations

Claude Code should block (refuse) operations if:

1. **PRD is incomplete** — Can't implement without clear requirements
2. **Performance budgets can't be met** — Can't ship code that violates budgets
3. **Security policies violated** — Can't include hardcoded secrets or dangerous patterns
4. **Test coverage inadequate** — Can't ship code with < 80% coverage
5. **Design system not followed** — All UI must match ui_kit.md
6. **Non-goals requested** — Can't build features explicitly excluded
7. **Constraints violated** — Can't ignore technical or business limits

**Policy:** Block early and clearly. Better to fail and ask for clarification than ship broken code.

---

## Escalation Path

When blocking an operation, escalate like this:

```
❌ CANNOT IMPLEMENT: [Feature Name]

Issue: [Specific problem]
- [Blocking reason #1]
- [Blocking reason #2]

Required Action:
1. [What human needs to do to unblock]
2. [What AI will do once unblocked]

Examples:
- If PRD missing: "Add acceptance criteria to feature Y"
- If budget exceeded: "Remove feature X or extend timeline"
- If conflicting requirements: "Clarify requirement A vs B"

Status: WAITING FOR HUMAN DECISION
```

---

## Related Documents
- **[HOW_IT_WORKS.md](../../HOW_IT_WORKS.md)** — How policies are enforced
- **[hooks/](../hooks/)** — Automated policy enforcement scripts
- **[agents/](../agents/)** — Agent-specific guidelines

---

**Remember:** These policies exist to ensure quality, security, and maintainability. They're not arbitrary restrictions. Follow them religiously.


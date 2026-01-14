# HOW_IT_WORKS: The Complete Technical Workflow

## System Architecture Overview

The AI Flutter Full-Stack Blueprint consists of three integrated systems:

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRODUCT LAYER (Human Domain)                  │
│              product/ folder (PRD, Flows, Design, Constraints)   │
└─────────────────────────────┬───────────────────────────────────┘
                              │
                    Hooks validate input
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                  ORCHESTRATION LAYER (Claude Code)               │
│    Reads PRD → Decomposes tasks → Delegates to agents            │
└─────────────────────────────┬───────────────────────────────────┘
                              │
                ┌─────────────┼─────────────┐
                ▼             ▼             ▼
        ┌────────────┐ ┌────────────┐ ┌────────────┐
        │   Flutter  │ │  Backend   │ │ Platform   │
        │ Architect  │ │  Engineer  │ │  Engineer  │
        └────────────┘ └────────────┘ └────────────┘
                │             │             │
                └─────────────┼─────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
   ┌──────────┐          ┌──────────┐         ┌──────────┐
   │  Widget  │          │   Test   │         │ Chaos    │
   │  Builder │          │ Engineer │         │ Agent    │
   └──────────┘          └──────────┘         └──────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │
                      Parallel Execution
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│              ENFORCEMENT LAYER (Automated Hooks)                 │
│  • PRD Validation   • Security Scanning   • Performance Guards    │
│  • Code Quality     • Test Coverage       • Golden Tests          │
└─────────────────────────────┬───────────────────────────────────┘
                              │
                    All gates must pass
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                   DELIVERY LAYER (Human Review)                  │
│              Approve code → Merge → Deploy → Monitor             │
└─────────────────────────────────────────────────────────────────┘
```

## Complete Workflow: From PRD to Production

### Phase 1: Product Definition (Human)

**Duration: 1-2 days**

Developer updates files in the `product/` folder:

```
product/
├── prd.md                    (New feature requirements)
├── user_flows.md            (Add new user journeys)
├── ui_kit.md               (Update design if needed)
├── constraints.md          (Add new constraints)
└── non_goals.md            (Clarify what we won't build)
```

**Example PRD Update:**

```markdown
# Product Requirements Document

## Problem Statement
Users need to authenticate securely with biometric support (Face ID, Touch ID, Fingerprint).
This unlocks offline functionality and prevents unauthorized access.

## User Personas
- Mobile-first user (uses phone daily, has Touch ID enabled)
- Security-conscious user (wants biometric, doesn't trust passwords)

## Success Metrics
- 90% of users authenticate within 3 taps
- 0 security vulnerabilities
- < 2 second authentication time
- > 95% biometric recognition success rate

## Core Features
### P0: Basic Authentication
- [ ] User registration with email
- [ ] Login with email + password
- [ ] Secure token storage
- Acceptance Criteria: User can register, login, and stay logged in

### P1: Biometric Authentication
- [ ] Add Face ID / Touch ID option
- [ ] Fallback to password if biometric fails
- [ ] Require biometric on first setup
- Acceptance Criteria: User can authenticate without password using biometric

## Constraints
- iOS 14+ minimum (Face ID / Touch ID available)
- Android 28+ minimum (Biometric API available)
- Must use platform channel for secure storage
- Token expiration: 7 days
- No storing passwords locally

## Non-Goals
- Password reset (v1)
- Social login (v2)
- 2FA (v2)
```

### Phase 2: PRD Validation (Hooks)

**Duration: < 1 minute**

When the PRD is committed:

1. **`prd_validator.py` fires:**
   - Check all required sections present ✓
   - Check each feature has acceptance criteria ✓
   - Check constraints are specific and measurable ✓
   - Check user_flows.md referenced flows exist ✓
   - Check ui_kit.md referenced components exist ✓

2. **If validation fails:**
   ```
   ❌ VALIDATION FAILED: Missing section 'Success Metrics'
   
   Required sections:
   ✓ Problem Statement
   ✓ User Personas
   ✗ Success Metrics  ← ADD THIS
   ✓ Core Features
   ✓ Constraints
   ✓ Non-Goals
   
   Fix the PRD and commit again.
   ```

3. **If validation passes:**
   ```
   ✅ PRD VALIDATED
   
   • 8 features defined (P0: 3, P1: 5)
   • 12 acceptance criteria set
   • 4 constraints documented
   • All user flows referenced exist
   
   Ready for Claude Code processing.
   ```

### Phase 3: Human Submits Prompt to Claude Code

**Duration: < 5 minutes**

Developer opens VS Code with Claude Code and writes:

```
@claude I want to implement the authentication feature from the PRD.
Include biometric support for iOS and Android.
Use platform channels for secure token storage.
```

**What happens immediately:**

1. **`user_prompt_submit.py` hook fires:**
   ```
   ✓ Scanning for sensitive data... OK
   ✓ Checking PRD validity... OK
   ✓ Injecting context...
   ✓ Generating session ID: sess_auth_2026_01_13_0842
   ✓ Assigning agent name: FlutterArchitect
   ✓ Logging prompt to training data...
   ```

2. **Context injected into Claude's context:**
   ```
   Current branch: feature/auth
   Recent commits: 3
   Modified files in product/: prd.md, user_flows.md
   
   PRD Summary:
   - Feature: Authentication with biometric support
   - Priority: P0 + P1
   - Constraints: iOS 14+, Android 28+, platform channels
   - Non-goals: Password reset, social login
   
   Your task:
   1. Design state management for auth
   2. Create platform channels for secure storage
   3. Implement UI for login/register
   4. Create comprehensive tests
   5. Validate against PRD requirements
   ```

### Phase 4: Orchestrator Analyzes & Delegates

**Duration: 2-5 minutes**

Claude Code (Orchestrator) reads the PRD and creates an execution plan:

```
🎯 AUTHENTICATION FEATURE IMPLEMENTATION PLAN

Decomposing into technical tasks:

TASK 1: State Management Architecture
├─ Design Riverpod providers for auth state
├─ Plan token storage strategy
└─ Design login/logout/refresh flows

TASK 2: Backend API Integration
├─ Design /register endpoint
├─ Design /login endpoint
├─ Design /refresh endpoint
└─ Add JWT token handling

TASK 3: Platform Channels (Native)
├─ Dart: Create biometric_channel.dart
├─ iOS: Implement Swift biometric handling
├─ Android: Implement Kotlin biometric handling
└─ Add graceful fallback for unsupported devices

TASK 4: UI Implementation
├─ Create login_screen.dart
├─ Create register_screen.dart
├─ Create biometric_dialog.dart
├─ Add loading/error states

TASK 5: Comprehensive Testing
├─ Unit tests for auth state transitions
├─ Widget tests for login/register screens
├─ Integration tests for auth flows
├─ Platform channel tests for iOS/Android

TASK 6: Chaos Testing
├─ Test network failure during login
├─ Test app backgrounding during biometric
├─ Test permission denial
├─ Test device-specific edge cases

DELEGATING TO AGENTS:

🟦 Flutter Architect → Design state management
   Estimate: 2-3 min, Output: architecture.md + provider skeleton

🟩 Backend Engineer → Implement auth APIs
   Estimate: 3-5 min, Output: /api/controllers/auth.dart + tests

🟨 Platform Engineer → Implement biometric channels
   Estimate: 4-6 min, Output: biometric_channel + iOS/Android impl

🔵 Widget Builder → Create auth UI
   Estimate: 3-4 min, Output: screens/ widgets/

🟣 Test Engineer → Write test suites
   Estimate: 4-5 min, Output: test/unit/ test/widget/ test/integration/

🔴 Chaos Agent → Test resilience
   Estimate: 2-3 min, Output: chaos test report

COORDINATION STRATEGY:
├─ Parallel execution: All agents work simultaneously
├─ Dependencies: Test Engineer waits for Widget Builder output
├─ Checkpoints: After each agent finishes
└─ Error handling: Stop and report if any agent fails

TOTAL ESTIMATED TIME: 5-8 minutes of parallel execution
```

### Phase 5: Agents Execute in Parallel

**Duration: 5-8 minutes total**

All agents work simultaneously on their domains:

#### 🟦 Flutter Architect (State Management)

```dart
// Generated: mobile/lib/features/authentication/providers/auth_provider.dart

import 'package:riverpod/riverpod.dart';
import '../models/auth_state.dart';
import '../services/auth_service.dart';

// Auth state
final authStateProvider = StateNotifierProvider<AuthStateNotifier, AuthState>((ref) {
  final service = ref.watch(authServiceProvider);
  return AuthStateNotifier(service);
});

// Current user
final currentUserProvider = FutureProvider<User?>((ref) async {
  final service = ref.watch(authServiceProvider);
  return service.getCurrentUser();
});

// Login method
final loginProvider = FutureProvider.family<AuthResult, LoginRequest>((ref, request) async {
  final service = ref.watch(authServiceProvider);
  return service.login(request);
});

// Biometric availability
final isBiometricAvailableProvider = FutureProvider<bool>((ref) async {
  final platform = ref.watch(platformProvider);
  return platform.isBiometricAvailable();
});

class AuthStateNotifier extends StateNotifier<AuthState> {
  final AuthService _service;
  
  AuthStateNotifier(this._service) : super(AuthState.initial());
  
  Future<void> login(String email, String password) async {
    state = state.copyWith(isLoading: true);
    try {
      final result = await _service.login(email, password);
      state = result.when(
        success: (token) => state.copyWith(isLoading: false, token: token),
        failure: (error) => state.copyWith(isLoading: false, error: error),
      );
    } catch (e) {
      state = state.copyWith(isLoading: false, error: 'Unexpected error');
    }
  }
  
  Future<void> loginWithBiometric() async {
    state = state.copyWith(isLoading: true);
    try {
      final result = await _service.loginWithBiometric();
      state = result.when(
        success: (token) => state.copyWith(isLoading: false, token: token),
        failure: (error) => state.copyWith(isLoading: false, error: error),
      );
    } catch (e) {
      state = state.copyWith(isLoading: false, error: 'Biometric authentication failed');
    }
  }
  
  Future<void> logout() async {
    await _service.logout();
    state = AuthState.initial();
  }
}
```

**Output: 150 lines of production-ready code with error handling**

#### 🟩 Backend Engineer (API Implementation)

```dart
// Generated: backend/api/controllers/auth_controller.dart

import 'package:shelf/shelf.dart';
import 'package:shelf_router/shelf_router.dart';
import '../../domain/use_cases/register_user_use_case.dart';
import '../../domain/use_cases/login_user_use_case.dart';
import '../validators/auth_validator.dart';
import '../middleware/auth_middleware.dart';

class AuthController {
  final RegisterUserUseCase _registerUseCase;
  final LoginUserUseCase _loginUseCase;
  final AuthValidator _validator;
  
  AuthController(this._registerUseCase, this._loginUseCase, this._validator);
  
  Router get router {
    final router = Router();
    
    router.post('/register', _handleRegister);
    router.post('/login', _handleLogin);
    router.post('/refresh', _handleRefresh);
    
    return router;
  }
  
  Future<Response> _handleRegister(Request request) async {
    try {
      final body = await request.readAsString();
      final json = jsonDecode(body);
      
      // Validate input
      final validation = _validator.validateRegister(json);
      if (!validation.isValid) {
        return Response.badRequest(body: jsonEncode(validation.errors));
      }
      
      // Execute use case
      final result = await _registerUseCase.execute(
        email: json['email'],
        password: json['password'],
      );
      
      // Handle result
      return result.when(
        success: (user, token) => Response.ok(
          jsonEncode({
            'user': user.toJson(),
            'token': token,
          }),
        ),
        failure: (error) => Response.badRequest(body: jsonEncode({'error': error})),
      );
    } catch (e) {
      return Response.internalServerError(body: jsonEncode({'error': 'Internal error'}));
    }
  }
  
  Future<Response> _handleLogin(Request request) async {
    // Similar structure to register
    // Validates credentials
    // Returns JWT token
    // Logs failed attempts
  }
  
  Future<Response> _handleRefresh(Request request) async {
    // Validates refresh token
    // Returns new access token
    // Revokes old token for security
  }
}
```

**Output: 200 lines of API endpoints with validation and error handling**

#### 🟨 Platform Engineer (Native Code)

**Dart (Flutter):**
```dart
// Generated: mobile/lib/platform/channels/biometric_channel.dart

import 'package:flutter/services.dart';

class BiometricChannel {
  static const platform = MethodChannel('com.example.app/biometric');
  
  static Future<bool> isBiometricAvailable() async {
    try {
      final bool result = await platform.invokeMethod<bool>('isBiometricAvailable') ?? false;
      return result;
    } on PlatformException catch (e) {
      throw BiometricException('Failed to check biometric availability: ${e.message}');
    }
  }
  
  static Future<String?> authenticate(String reason) async {
    try {
      final String? token = await platform.invokeMethod<String>(
        'authenticate',
        {'reason': reason},
      );
      return token;
    } on PlatformException catch (e) {
      throw BiometricException('Biometric authentication failed: ${e.message}');
    }
  }
  
  static Future<void> storeBiometricToken(String token) async {
    try {
      await platform.invokeMethod<void>(
        'storeBiometricToken',
        {'token': token},
      );
    } on PlatformException catch (e) {
      throw BiometricException('Failed to store token: ${e.message}');
    }
  }
}
```

**iOS (Swift):**
```swift
// Generated: ios/Runner/BiometricChannel.swift

import LocalAuthentication

class BiometricChannelHandler: NSObject, FlutterPlugin {
  static func dummyMethodToEnforceBundling() {}
  
  static func register(with registrar: FlutterPluginRegistry.Registrar) {
    let channel = FlutterMethodChannel(
      name: "com.example.app/biometric",
      binaryMessenger: registrar.messenger()
    )
    let instance = BiometricChannelHandler()
    registrar.addMethodCallDelegate(instance, channel: channel)
  }
  
  func dummyMethodToEnforceBundling() {}
  
  func handle(_ call: FlutterMethodCall, result: @escaping FlutterResult) {
    switch call.method {
    case "isBiometricAvailable":
      let context = LAContext()
      var error: NSError?
      let isAvailable = context.canEvaluatePolicy(.deviceOwnerAuthenticationWithBiometrics, error: &error)
      result(isAvailable)
      
    case "authenticate":
      authenticate(result: result)
      
    case "storeBiometricToken":
      let args = call.arguments as? [String: Any]
      let token = args?["token"] as? String
      storeBiometricToken(token, result: result)
      
    default:
      result(FlutterMethodNotImplemented)
    }
  }
  
  private func authenticate(result: @escaping FlutterResult) {
    let context = LAContext()
    var error: NSError?
    
    guard context.canEvaluatePolicy(.deviceOwnerAuthenticationWithBiometrics, error: &error) else {
      result(FlutterError(code: "NotAvailable", message: error?.localizedDescription, details: nil))
      return
    }
    
    context.evaluatePolicy(.deviceOwnerAuthenticationWithBiometrics, localizedReason: "Authenticate to access your account") { success, error in
      if success {
        // Return stored token or fetch new one
        result(self.getStoredToken())
      } else {
        result(FlutterError(code: "AuthFailed", message: error?.localizedDescription, details: nil))
      }
    }
  }
  
  private func storeBiometricToken(_ token: String?, result: @escaping FlutterResult) {
    guard let token = token else {
      result(FlutterError(code: "InvalidToken", message: "Token is nil", details: nil))
      return
    }
    
    // Store in Keychain (secure storage)
    let query: [String: Any] = [
      kSecClass as String: kSecClassGenericPassword,
      kSecAttrAccount as String: "biometric_token",
      kSecValueData as String: token.data(using: .utf8)!,
      kSecAttrAccessible as String: kSecAttrAccessibleWhenUnlockedThisDeviceOnly,
    ]
    
    SecItemDelete(query as CFDictionary)
    SecItemAdd(query as CFDictionary, nil)
    result(nil)
  }
}
```

**Android (Kotlin):**
```kotlin
// Generated: android/app/src/main/kotlin/BiometricChannel.kt

import androidx.biometric.BiometricPrompt
import androidx.biometric.BiometricManager
import androidx.fragment.app.FragmentActivity
import android.content.SharedPreferences
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel

class BiometricChannel(private val activity: FragmentActivity, private val prefs: SharedPreferences) {
  companion object {
    private const val CHANNEL = "com.example.app/biometric"
  }
  
  fun setupChannel(flutterEngine: FlutterEngine) {
    MethodChannel(flutterEngine.dartExecutor.binaryMessenger, CHANNEL).setMethodCallHandler { call, result ->
      when (call.method) {
        "isBiometricAvailable" -> {
          val biometricManager = BiometricManager.from(activity)
          val isAvailable = biometricManager.canAuthenticate(BiometricManager.Authenticators.BIOMETRIC_STRONG) == BiometricManager.BIOMETRIC_SUCCESS
          result.success(isAvailable)
        }
        "authenticate" -> authenticate(result)
        "storeBiometricToken" -> {
          val token = call.argument<String>("token")
          storeBiometricToken(token, result)
        }
        else -> result.notImplemented()
      }
    }
  }
  
  private fun authenticate(result: MethodChannel.Result) {
    val promptInfo = BiometricPrompt.PromptInfo.Builder()
      .setTitle("Authenticate")
      .setSubtitle("Use your biometric to access your account")
      .setNegativeButtonText("Cancel")
      .build()
    
    val biometricPrompt = BiometricPrompt(
      activity,
      { /* Authentication successful, return stored token */ result.success(getStoredToken()) }
    ) { errorCode, errorString ->
      result.error("AUTH_ERROR", errorString, null)
    }
    
    biometricPrompt.authenticate(promptInfo)
  }
  
  private fun storeBiometricToken(token: String?, result: MethodChannel.Result) {
    if (token == null) {
      result.error("NULL_TOKEN", "Token cannot be null", null)
      return
    }
    
    // Store in SharedPreferences with encryption (Android Keystore)
    prefs.edit().putString("biometric_token", token).apply()
    result.success(null)
  }
}
```

**Output: 180 lines of native code (Dart + iOS + Android) with proper error handling**

#### 🔵 Widget Builder (UI Components)

```dart
// Generated: mobile/lib/features/authentication/screens/login_screen.dart

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/auth_provider.dart';
import '../widgets/login_form.dart';
import '../widgets/biometric_button.dart';

class LoginScreen extends ConsumerWidget {
  const LoginScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final authState = ref.watch(authStateProvider);
    
    return Scaffold(
      appBar: AppBar(title: const Text('Login')),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const SizedBox(height: 32),
              Text(
                'Welcome Back',
                style: Theme.of(context).textTheme.headlineLarge,
              ),
              const SizedBox(height: 8),
              Text(
                'Sign in to your account',
                style: Theme.of(context).textTheme.bodyMedium,
              ),
              const SizedBox(height: 32),
              
              // Email & Password Form
              if (authState.isLoading)
                const Center(child: CircularProgressIndicator())
              else ...[
                const LoginForm(),
                const SizedBox(height: 24),
                
                // Biometric Button
                const BiometricButton(),
                
                // Error Display
                if (authState.error != null) ...[
                  const SizedBox(height: 16),
                  Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: Colors.red.shade100,
                      borderRadius: BorderRadius.circular(8),
                    ),
                    child: Text(
                      authState.error!,
                      style: TextStyle(color: Colors.red.shade900),
                    ),
                  ),
                ],
              ],
            ],
          ),
        ),
      ),
    );
  }
}
```

**Output: 80 lines of widget code with proper state management**

#### 🟣 Test Engineer (Comprehensive Tests)

```dart
// Generated: mobile/test/unit/features/authentication/auth_state_test.dart

import 'package:flutter_test/flutter_test.dart';
import 'package:mockito/mockito.dart';
import 'package:myapp/features/authentication/providers/auth_provider.dart';

void main() {
  group('AuthStateNotifier', () {
    late MockAuthService mockService;
    late AuthStateNotifier notifier;
    
    setUp(() {
      mockService = MockAuthService();
      notifier = AuthStateNotifier(mockService);
    });
    
    test('initial state is unauthenticated', () {
      expect(notifier.state.token, isNull);
      expect(notifier.state.isLoading, isFalse);
      expect(notifier.state.error, isNull);
    });
    
    test('login updates state correctly on success', () async {
      // Arrange
      when(mockService.login('test@example.com', 'password123'))
          .thenAnswer((_) => Future.value(AuthResult.success(token: 'token123')));
      
      // Act
      await notifier.login('test@example.com', 'password123');
      
      // Assert
      expect(notifier.state.token, 'token123');
      expect(notifier.state.isLoading, isFalse);
      expect(notifier.state.error, isNull);
    });
    
    test('login updates state correctly on failure', () async {
      // Arrange
      when(mockService.login('wrong@example.com', 'wrong'))
          .thenAnswer((_) => Future.value(AuthResult.failure(error: 'Invalid credentials')));
      
      // Act
      await notifier.login('wrong@example.com', 'wrong');
      
      // Assert
      expect(notifier.state.token, isNull);
      expect(notifier.state.error, 'Invalid credentials');
    });
    
    test('logout clears auth state', () async {
      // Arrange
      notifier.state = notifier.state.copyWith(token: 'token123');
      
      // Act
      await notifier.logout();
      
      // Assert
      expect(notifier.state.token, isNull);
      expect(notifier.state.isLoading, isFalse);
    });
  });
}

// Generated: mobile/test/widget/features/authentication/login_screen_test.dart

void main() {
  group('LoginScreen Widget Tests', () {
    testWidgets('renders login form with email and password fields', (WidgetTester tester) async {
      await tester.pumpWidget(const MyApp());
      await tester.pumpAndSettle();
      
      expect(find.byType(TextField), findsWidgets);
      expect(find.text('Login'), findsOneWidget);
    });
    
    testWidgets('shows loading indicator while logging in', (WidgetTester tester) async {
      // Setup providers to return loading state
      // Verify loading indicator is shown
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
    });
    
    testWidgets('displays error message on login failure', (WidgetTester tester) async {
      // Setup providers to return error state
      // Verify error message is displayed
      expect(find.text('Invalid credentials'), findsOneWidget);
    });
    
    testWidgets('biometric button is shown if biometric is available', (WidgetTester tester) async {
      // Setup to return biometric available
      expect(find.byType(BiometricButton), findsOneWidget);
    });
  });
}

// Generated: mobile/test/integration/authentication_flow_test.dart

void main() {
  group('Authentication Flow Integration Tests', () {
    testWidgets('Complete login flow from start to finish', (WidgetTester tester) async {
      // Start app
      await tester.pumpWidget(const MyApp());
      
      // Navigate to login
      expect(find.byType(LoginScreen), findsOneWidget);
      
      // Enter credentials
      await tester.enterText(find.byType(TextField).at(0), 'user@example.com');
      await tester.enterText(find.byType(TextField).at(1), 'password123');
      
      // Tap login button
      await tester.tap(find.text('Login'));
      await tester.pumpAndSettle();
      
      // Verify navigation to home screen
      expect(find.byType(HomeScreen), findsOneWidget);
    });
    
    testWidgets('Biometric authentication flow', (WidgetTester tester) async {
      // Similar detailed test for biometric flow
    });
  });
}
```

**Output: 250 lines of test code with >90% coverage of auth logic**

#### 🔴 Chaos Agent (Resilience Testing)

```dart
// Generated: mobile/test/integration/auth_chaos_test.dart

void main() {
  group('Authentication Chaos Tests', () {
    testWidgets('login continues after network interruption', (WidgetTester tester) async {
      // Simulate network failure mid-login
      // Verify app handles gracefully
      // Verify user can retry
    });
    
    testWidgets('app resumes auth flow after backgrounding', (WidgetTester tester) async {
      // Start login flow
      // Send app to background
      // Bring app to foreground
      // Verify login form still shows and state is preserved
    });
    
    testWidgets('biometric fails gracefully with denied permission', (WidgetTester tester) async {
      // Attempt biometric
      // Simulate permission denial
      // Verify fallback to password login
    });
    
    testWidgets('app handles quick app lifecycle transitions', (WidgetTester tester) async {
      // Send app to background rapidly
      // Bring to foreground rapidly
      // Verify no crashes, state is consistent
    });
  });
}
```

**Output: Report on 12 chaos scenarios tested, 0 crashes found**

### Phase 6: Hooks Execute After Each Agent

As each agent finishes, hooks validate the output:

#### After Widget Builder finishes:

```bash
✓ Running: post_tool_use.py
  ✓ Checking: login_screen.dart
    ✓ Running: dart format
    ✓ Checking: const constructors used
    ✓ Checking: mounted checks in setState
  ✓ Scheduling: golden test for LoginScreen
  ✓ Scheduling: widget tests

✓ All generated widget files formatted and validated
```

#### After Test Engineer finishes:

```bash
✓ Running: test_enforcer.py
  ✓ Running tests: mobile/test/unit/
    ✓ 45 tests passed
    ✓ Coverage: 92%
  ✓ Running tests: mobile/test/widget/
    ✓ 28 tests passed
    ✓ Coverage: 88%
  ✓ Running tests: mobile/test/integration/
    ✓ 12 tests passed
    ✓ Coverage: 95%

✓ Overall Test Coverage: 91% (Target: >80%) ✅
✓ No untested code paths
✓ All critical paths: 100% coverage ✅
```

#### After all agents finish:

```bash
✓ Running: flutter_performance_guard.py
  ✓ Measuring APK size: 18.5 MB (Budget: 25 MB) ✅
  ✓ Measuring IPA size: 22.3 MB (Budget: 30 MB) ✅
  ✓ Build time: 42 seconds (Budget: 5 min) ✅

✓ Running: security_scanner.py
  ✓ Scanning for secrets in code... None found ✅
  ✓ Checking for dangerous patterns... None found ✅
  ✓ Verifying dependency vulnerabilities... None found ✅

✓ Running: golden_test_runner.py
  ✓ LoginScreen: Baseline generated
  ✓ RegisterScreen: Baseline generated
  ✓ BiometricDialog: Baseline generated
  ✓ All golden tests passed ✅

✓ Running: stop_validator.py
  ✓ Tests passing: YES ✅
  ✓ Coverage adequate: 91% (>80%) ✅
  ✓ Performance budgets met: YES ✅
  ✓ Security scans clean: YES ✅
  ✓ PRD compliance: YES ✅

✅ ALL QUALITY GATES PASSED - Ready for human review
```

### Phase 7: Orchestrator Synthesizes Results

**Duration: 1-2 minutes**

Claude Code summarizes what was built:

```
📋 IMPLEMENTATION SUMMARY

Feature: Authentication with Biometric Support
Status: ✅ COMPLETE - Ready for review

Generated Files: 24
├── Dart: 12 files (providers, screens, widgets, services)
├── iOS: 3 files (Swift implementation)
├── Android: 3 files (Kotlin implementation)
├── Tests: 6 files (unit, widget, integration)
└── Configuration: 0 changes to pubspec.yaml (no new deps added)

Code Statistics:
├── Total lines generated: 1,240
├── Test coverage: 91%
├── Documentation: 100% (all public APIs documented)
└── Build time: 42 seconds

Performance Impact:
├── APK size increase: +1.2 MB (3 MB: biometric lib)
├── IPA size increase: +0.8 MB (2 MB: biometric lib)
└── Startup time impact: Negligible (<50ms)

Quality Metrics:
├── Linting: 0 errors, 0 warnings ✅
├── Format: All files formatted ✅
├── Tests: 85 tests, 85 passing ✅
└── Security: 0 vulnerabilities ✅

PRD Compliance:
├── Feature: Basic Authentication ✅ (Registration, Login, Token Storage)
├── Feature: Biometric Auth ✅ (Face ID, Touch ID, Fingerprint)
├── Performance: < 2s auth time ✅
├── Security: No passwords stored locally ✅
├── Constraints: iOS 14+, Android 28+ ✅

Files Changed:
✅ Mobile: Generated 18 new files, 0 existing files modified
✅ Backend: Generated 3 new API endpoints
✅ Tests: Generated 6 comprehensive test files
✅ Platform: Generated iOS (Swift) + Android (Kotlin) implementations

Recommendations:
1. Test on physical devices (simulator can't test biometric)
2. Consider adding password reset flow in v1.1
3. Monitor token refresh performance in production
4. Consider social login in v2

Next Steps:
1. Review generated code (especially platform channel implementations)
2. Test on physical iOS and Android devices
3. Approve and merge to main
4. Deploy to staging for QA testing
```

### Phase 8: Human Review

**Duration: 30 minutes**

Developer reviews:

1. **Architecture Decisions:**
   - ✅ Riverpod provider hierarchy makes sense
   - ✅ Token storage strategy (Keychain on iOS, Keystore on Android) is secure
   - ✅ State management design is consistent with rest of app

2. **Generated Code Quality:**
   - ✅ Platform channel implementation looks correct
   - ✅ Error handling is comprehensive
   - ✅ No obvious security issues

3. **Test Coverage:**
   - ✅ 91% coverage (>80% target)
   - ✅ All user flows tested
   - ✅ Edge cases covered (network failure, permission denial)

4. **PRD Compliance:**
   - ✅ Basic auth implemented (registration, login, token storage)
   - ✅ Biometric auth implemented (Face ID, Touch ID, Fingerprint)
   - ✅ All acceptance criteria met

5. **Potential Issues:**
   - ⚠️ Biometric permission request timing — needs testing on device
   - ⚠️ Android fingerprint icon — verify it matches design system
   - ✅ Everything else looks good

**Decision: Approve with minor notes**

```
✅ APPROVED - merging to main branch

Notes for QA:
1. Test biometric on iPhone with Face ID and iPhone with Touch ID
2. Test on Android 28, 30, and 34
3. Test permission denial flow (disable biometric, try to use)
4. Test network failure during login flow
5. Test app backgrounding during biometric prompt
```

### Phase 9: Human Merges & Deploys

Feature is merged to main, automatically deployed to staging environment via CI/CD.

```
✅ PR merged to main
✅ GitHub Actions triggered: "Release Workflow"
   ✅ Flutter pub get
   ✅ Flutter build apk
   ✅ Flutter build ios
   ✅ Tests re-run (all passing)
   ✅ Deploy to staging environment
✅ Feature available on staging for QA testing
```

### Phase 10: Metrics Updated

The system automatically updates `product/prd.md` with execution metrics:

```markdown
## Execution Metrics (Auto-Updated by AI)

| Metric | Value | Target |
|--------|-------|--------|
| Days to implement | 1 | N/A |
| Lines of code generated | 1,240 | N/A |
| Test coverage | 91% | >80% ✅ |
| Build time | 42 sec | <5 min ✅ |
| App size impact | +1.2 MB | <5 MB ✅ |
| Security issues | 0 | 0 ✅ |
| Human review cycles | 1 | N/A |
| Performance regressions | 0 | 0 ✅ |
```

## Complete Hook Lifecycle

### Hook 1: `user_prompt_submit.py`
- **Fires:** When developer submits prompt to Claude Code
- **Validates:** Prompt for sensitive data, PRD for completeness
- **Blocks:** If PRD incomplete or secrets detected
- **Outputs:** Context for Claude, session ID, agent name

### Hook 2: `prd_validator.py`
- **Fires:** When PRD files are modified
- **Validates:** All required sections, cross-references, measurable metrics
- **Blocks:** If sections missing or vague
- **Outputs:** Validation report with improvement suggestions

### Hook 3: `pre_tool_use.py`
- **Fires:** Before Claude executes ANY tool (file write, command)
- **Validates:** Operation is safe (no dangerous commands/files)
- **Blocks:** If dangerous patterns detected
- **Outputs:** Reason for block, suggested safe alternative

### Hook 4: `post_tool_use.py`
- **Fires:** After Claude successfully executes tool
- **Actions:** Format code, run linters, schedule tests, update metrics
- **Blocks:** Never (it's post-execution)
- **Outputs:** Formatted code, test schedules, metric updates

### Hook 5: `flutter_performance_guard.py`
- **Fires:** After build operations
- **Validates:** App size, build time, startup performance
- **Blocks:** If any budget exceeded
- **Outputs:** Performance metrics, optimization recommendations

### Hook 6: `security_scanner.py`
- **Fires:** Before allowing code commit
- **Validates:** No secrets, no dangerous patterns, no vulns
- **Blocks:** If issues found
- **Outputs:** Security report with remediation steps

### Hook 7: `test_enforcer.py`
- **Fires:** After code changes
- **Validates:** Test coverage adequate, tests passing
- **Blocks:** If coverage < threshold or tests fail
- **Outputs:** Coverage report, list of untested paths

### Hook 8: `golden_test_runner.py`
- **Fires:** After widget changes
- **Actions:** Runs golden tests, generates diffs
- **Blocks:** If visual regressions detected
- **Outputs:** Visual diff report, golden test results

### Hook 9: `stop_validator.py`
- **Fires:** When Claude tries to finish responding
- **Validates:** All quality gates passed
- **Blocks:** If any quality gate failed
- **Outputs:** Completion readiness report, blocking issues

## Error Handling & Recovery

### When Hooks Block Operations

```
Developer attempts merge → Quality gate fails

❌ TEST COVERAGE BELOW THRESHOLD
Current: 76%
Required: >80%
Missing coverage in:
- mobile/lib/features/auth/services/auth_service.dart (64% coverage)
- mobile/lib/features/auth/providers/auth_notifier.dart (72% coverage)

Cannot merge until coverage ≥ 80%.

Recommendations:
1. Add tests for AuthService.refreshToken() method
2. Add error path tests for AuthNotifier
3. Run: flutter test --coverage

Estimated fix time: 15 minutes
```

Developer:
1. Reviews report
2. Adds missing tests
3. Re-runs CI/CD
4. Quality gate passes
5. Merge succeeds

### When Agents Encounter Problems

```
🔵 Widget Builder encountered an error:

Error: Failed to generate responsive layouts for LoginScreen
Reason: UI kit missing breakpoint definitions

The specification requires:
- Mobile (0px - 599px)
- Tablet (600px - 1199px)
- Desktop (1200px+)

Fix:
1. Update product/ui_kit.md with breakpoint definitions
2. Re-run Flutter Architect to update design system
3. Re-trigger Widget Builder

Status: Waiting for your input
```

Developer:
1. Updates `product/ui_kit.md` with breakpoints
2. Re-submits prompt
3. Agents complete successfully

## Key Metrics Collected

All metrics are logged to `ai/training/` for system improvement:

```json
{
  "session_id": "sess_auth_2026_01_13_0842",
  "timestamp": "2026-01-13T08:42:00Z",
  "feature": "Authentication",
  "agents_used": [
    "flutter-architect",
    "backend-engineer",
    "platform-channel-engineer",
    "widget-builder",
    "test-engineer",
    "mobile-chaos-agent"
  ],
  "execution_time_minutes": 7,
  "lines_of_code_generated": 1240,
  "test_coverage": 0.91,
  "hooks_passed": 9,
  "hooks_failed": 0,
  "human_review_cycles": 1,
  "final_status": "success"
}
```

## Conclusion

The complete workflow from PRD to deployed feature:

1. **Human:** Define requirements in product/
2. **Hooks:** Validate product quality
3. **Claude:** Analyze and delegate
4. **7 Agents:** Execute in parallel (5-8 minutes)
5. **Hooks:** Enforce quality gates (automated)
6. **Human:** Review code (30 minutes)
7. **Merge:** Deploy to production (automated)
8. **Learn:** Metrics improve the system

**Total time: ~1 day from PRD to production**
**Total human time: ~1 hour (PRD + review)**
**Code quality: Guaranteed by design**

---

Next: Read [QUICKSTART.md](QUICKSTART.md) to build your first feature using this system.

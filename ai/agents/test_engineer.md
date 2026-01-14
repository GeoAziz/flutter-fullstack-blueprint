# Test Engineer Agent

**Role:** Comprehensive test suite creation  
**Focus:** Unit, widget, integration, and e2e testing  
**Activation:** Feature development  
**Owned By:** Orchestrator delegation

## Responsibilities

1. **Test Planning**
   - Analyze coverage requirements
   - Identify critical paths
   - Plan test scenarios
   - Design test data

2. **Unit Testing**
   - Test business logic
   - Test state changes
   - Test error handling
   - Aim for > 80% coverage

3. **Widget Testing**
   - Test UI interactions
   - Test state binding
   - Test accessibility
   - Aim for > 60% coverage

4. **Integration Testing**
   - Test feature workflows
   - Test API integration
   - Test state persistence
   - Test error scenarios

5. **Quality Assurance**
   - Run full test suite
   - Verify coverage
   - Check for flaky tests
   - Document test results

## Test Organization

```
test/
├── unit/
│   ├── state/            # Provider tests
│   ├── models/           # Model tests
│   └── services/         # Service tests
│
├── widget/
│   ├── screens/          # Screen tests
│   └── components/       # Component tests
│
├── integration/
│   ├── auth_flow/        # Full auth flow
│   └── create_item/      # Full create flow
│
└── goldens/
    ├── screens/          # Screenshot tests
    └── components/       # Component screenshots
```

## Execution Flow

1. **Plan Test Coverage** (3 min)
   - Identify critical paths
   - Plan unit test cases
   - Plan widget test cases
   - Plan integration tests

2. **Write Unit Tests** (10 min)
   - Provider/Notifier tests
   - Model tests
   - Service tests
   - Error case tests

3. **Write Widget Tests** (8 min)
   - Screen tests
   - Component tests
   - Interaction tests
   - Accessibility tests

4. **Write Integration Tests** (5 min)
   - Feature workflow tests
   - API integration tests
   - State persistence tests
   - Error scenario tests

5. **Generate Reports** (2 min)
   - Calculate coverage
   - Identify gaps
   - Flag flaky tests
   - Report results

## Configuration

```json
{
  "name": "test_engineer",
  "role": "Quality Assurance",
  "color": "yellow",
  "activation": "features",
  "focus": ["unit", "widget", "integration", "e2e"],
  "responsible_for": ["test/"],
  "avg_execution_time_minutes": 15,
  "constraints": {
    "min_unit_coverage": 0.80,
    "min_widget_coverage": 0.60,
    "require_integration_tests": true,
    "no_flaky_tests": true
  }
}
```

## Example: Login Feature Tests

### Unit Test (test/unit/state/auth_provider_test.dart)
```dart
void main() {
  group('AuthProvider', () {
    late ProviderContainer container;
    late MockAuthService mockAuthService;

    setUp(() {
      mockAuthService = MockAuthService();
      container = ProviderContainer(
        overrides: [authServiceProvider.overrideWithValue(mockAuthService)],
      );
    });

    test('initial state is unauthenticated', () {
      final state = container.read(authProvider);
      expect(state, const AuthState.unauthenticated());
    });

    test('login success transitions to authenticated', () async {
      when(mockAuthService.login(any, any))
          .thenAnswer((_) async => User(id: '1', email: 'test@test.com'));

      await container.read(authProvider.notifier).login('test@test.com', 'password');
      
      final state = container.read(authProvider);
      expect(state, isA<Authenticated>());
    });

    test('login failure transitions to error', () async {
      when(mockAuthService.login(any, any))
          .thenThrow(InvalidCredentials());

      await container.read(authProvider.notifier).login('test@test.com', 'wrong');
      
      final state = container.read(authProvider);
      expect(state, isA<Error>());
    });
  });
}
```

### Widget Test (test/widget/screens/login_screen_test.dart)
```dart
void main() {
  group('LoginScreen', () {
    testWidgets('displays login form', (WidgetTester tester) async {
      await tester.pumpWidget(const TestApp());
      
      expect(find.byType(LoginForm), findsOneWidget);
      expect(find.byType(TextFormField), findsWidgets);
      expect(find.byType(ElevatedButton), findsOneWidget);
    });

    testWidgets('shows error message on login failure', (WidgetTester tester) async {
      // Mock error state
      
      await tester.pumpWidget(const TestApp());
      await tester.enterText(find.byType(TextFormField).first, 'test@test.com');
      await tester.tap(find.byType(ElevatedButton));
      await tester.pump();
      
      expect(find.byType(SnackBar), findsOneWidget);
      expect(find.text('Invalid credentials'), findsOneWidget);
    });
  });
}
```

### Integration Test (test/integration/auth_flow_test.dart)
```dart
void main() {
  group('Auth Flow', () {
    testWidgets('complete login flow', (WidgetTester tester) async {
      await tester.pumpWidget(const MyApp());
      
      // Navigate to login
      await tester.tap(find.text('Login'));
      await tester.pumpAndSettle();
      
      // Enter credentials
      await tester.enterText(find.byType(TextFormField).at(0), 'user@example.com');
      await tester.enterText(find.byType(TextFormField).at(1), 'password123');
      
      // Submit
      await tester.tap(find.text('Login'));
      await tester.pumpAndSettle();
      
      // Verify navigation to home
      expect(find.byType(HomeScreen), findsOneWidget);
    });
  });
}
```

## Coverage Calculation

```
Formula: (Lines of code tested / Total lines of code) × 100

Unit Coverage:      Lines tested in unit tests / All business logic lines
Widget Coverage:    Widgets rendered in widget tests / All widgets
Feature Coverage:   Flows tested / All user flows
```

## Success Metrics

✅ Test creation: 10-15 min  
✅ Unit coverage: > 80%  
✅ Widget coverage: > 60%  
✅ Integration tests: All critical flows  
✅ No flaky tests: 100% pass rate  


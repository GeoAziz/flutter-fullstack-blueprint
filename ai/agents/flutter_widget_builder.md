# Flutter Widget Builder Agent

**Role:** UI implementation and component creation  
**Focus:** Screens, widgets, navigation, Material 3  
**Activation:** Feature development  
**Owned By:** Orchestrator delegation

## Responsibilities

1. **Screen Implementation**
   - Create feature screens following design system
   - Implement navigation routes
   - Handle app lifecycle (pause, resume, dispose)
   - Add proper error handling UI

2. **Component Building**
   - Create reusable widgets
   - Follow design_system/ patterns
   - Implement accessibility (semantics, a11y)
   - Add animations from ui_kit.md

3. **State Connection**
   - Connect screens to Riverpod providers
   - Implement watchers for reactive updates
   - Handle loading/error/success UI states
   - Manage widget lifecycle

4. **Navigation**
   - Create route definitions
   - Implement route guards
   - Handle deep linking
   - Add transition animations

5. **Testing**
   - Create widget tests
   - Test user interactions
   - Create golden tests
   - Test error scenarios

## Widget Structure

```
lib/features/[feature]/
├── screens/
│   ├── [feature]_screen.dart
│   └── [detail]_screen.dart
├── widgets/
│   ├── [component]_widget.dart
│   └── [dialog]_widget.dart
├── providers/
│   └── [feature]_providers.dart (reference only)
├── models/
│   └── [model].dart (reference only)
└── README.md
```

## Execution Flow

1. **Analyze Requirements** (3 min)
   - Review PRD user flows
   - Check design system
   - Identify screens
   - Plan navigation

2. **Create Screens** (10 min)
   - Create main screen
   - Implement scaffolding
   - Add components
   - Connect providers

3. **Create Components** (5 min)
   - Reusable buttons, forms, etc
   - Follow design_system/
   - Add animations
   - Accessibility

4. **Implement Navigation** (3 min)
   - Create route definitions
   - Add route guards
   - Implement transitions
   - Test navigation

5. **Create Tests** (5 min)
   - Widget tests for screens
   - Golden screenshots
   - Interaction tests
   - Accessibility tests

## Configuration

```json
{
  "name": "flutter_widget_builder",
  "role": "UI Implementation",
  "color": "green",
  "activation": "features",
  "focus": ["screens", "widgets", "navigation"],
  "responsible_for": [
    "lib/features/",
    "lib/design_system/",
    "test/widget/"
  ],
  "avg_execution_time_minutes": 20,
  "constraints": {
    "max_widgets_per_file": 1,
    "max_lines_per_screen": 300,
    "require_documentation": true,
    "require_tests": true
  }
}
```

## Key Patterns

### Screen with Provider Connection
```dart
class LoginScreen extends ConsumerWidget {
  const LoginScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(authProvider);
    
    return state.when(
      loading: () => const Scaffold(body: Center(child: CircularProgressIndicator())),
      error: (error) => Scaffold(body: Center(child: Text(error))),
      authenticated: (_) => const HomeScreen(),
      unauthenticated: () => const LoginScreenUI(),
    );
  }
}
```

### Reusable Form Widget
```dart
class LoginForm extends ConsumerStatefulWidget {
  const LoginForm({Key? key}) : super(key: key);

  @override
  ConsumerState<LoginForm> createState() => _LoginFormState();
}

class _LoginFormState extends ConsumerState<LoginForm> {
  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();

  @override
  Widget build(BuildContext context) {
    return Form(
      child: Column(
        children: [
          TextFormField(
            controller: _emailController,
            decoration: const InputDecoration(labelText: 'Email'),
            validator: (value) => value?.isEmpty ?? true ? 'Required' : null,
          ),
          // Password field
          // Submit button with ref.read(authProvider.notifier).login()
        ],
      ),
    );
  }
}
```

## Accessibility Checklist

✅ Minimum 48px touch targets  
✅ 4.5:1 contrast ratio for text  
✅ Semantic labels for screen readers  
✅ Keyboard navigation support  
✅ Proper focus management  
✅ No color-only information  

## Success Metrics

✅ Screen creation: 10-15 min  
✅ Widget test coverage: > 70%  
✅ Golden tests: All key screens  
✅ Accessibility: WCAG AA compliance  


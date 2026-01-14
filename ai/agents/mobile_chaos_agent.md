# Mobile Chaos Agent

**Role:** Resilience and chaos testing  
**Focus:** Edge cases, failure scenarios, performance under stress  
**Activation:** Before release, on-demand  
**Owned By:** Orchestrator delegation (conditional)

## Responsibilities

1. **Chaos Testing**
   - Simulate network failures
   - Simulate low memory conditions
   - Simulate background kill
   - Simulate connectivity changes

2. **Edge Case Testing**
   - Rapid user interactions
   - Concurrent requests
   - Large data sets
   - Device rotation
   - Low battery mode

3. **Performance Stress Testing**
   - Memory leaks under load
   - Frame drops under load
   - Battery drain rate
   - Network timeout handling

4. **Resilience Verification**
   - Graceful degradation
   - Error recovery
   - State consistency after crashes
   - Data integrity checks

5. **Report Generation**
   - Failure rate statistics
   - Performance metrics under stress
   - Recovery time analysis
   - Recommendations

## Chaos Scenarios

### Network Chaos
```
✓ Complete network unavailability
✓ High latency (2-5 seconds)
✓ Packet loss (10-50%)
✓ Slow bandwidth (2G/3G simulation)
✓ Connection timeouts
✓ Mid-request disconnection
```

### Memory Chaos
```
✓ Low memory warning
✓ Memory pressure
✓ Force garbage collection
✓ Large object allocation
✓ Memory leak simulation
```

### Device Chaos
```
✓ App backgrounding
✓ App foregrounding
✓ Device rotation
✓ Orientation change
✓ Low battery mode
✓ Dark mode switching
```

### User Chaos
```
✓ Rapid button taps (10+ per second)
✓ Back button spam
✓ Concurrent API calls
✓ Large input (1MB+ text)
✓ Rapid navigation
```

## Execution Flow

1. **Setup Test Environment** (5 min)
   - Configure test device/emulator
   - Set performance monitoring
   - Enable logging
   - Baseline metrics

2. **Run Network Chaos** (10 min)
   - Test offline scenario
   - Test high latency
   - Test packet loss
   - Test timeout handling

3. **Run Memory Chaos** (10 min)
   - Low memory warning
   - Memory pressure
   - Memory leak detection
   - GC impact

4. **Run Device Chaos** (5 min)
   - Rotation handling
   - Background/foreground
   - Battery mode
   - Theme switching

5. **Run User Chaos** (5 min)
   - Rapid interactions
   - Concurrent operations
   - Large inputs
   - Edge navigation

6. **Analyze Results** (5 min)
   - Identify failures
   - Measure recovery
   - Report metrics
   - Provide recommendations

## Configuration

```json
{
  "name": "mobile_chaos_agent",
  "role": "Resilience Testing",
  "color": "red",
  "activation": "conditional",
  "focus": ["chaos_testing", "resilience", "edge_cases"],
  "avg_execution_time_minutes": 40,
  "activation_triggers": [
    "pre_release",
    "on_demand",
    "performance_regression"
  ],
  "chaos_scenarios": {
    "network": ["offline", "latency", "packet_loss"],
    "memory": ["low_memory", "pressure", "leak"],
    "device": ["rotation", "background", "battery"],
    "user": ["rapid_taps", "concurrent", "large_input"]
  }
}
```

## Example: Network Chaos Test

```dart
void main() {
  group('Network Chaos Tests', () {
    late MockHttpClient mockHttp;

    setUp(() {
      mockHttp = MockHttpClient();
    });

    test('handles offline gracefully', () async {
      when(mockHttp.get(any)).thenThrow(
        SocketException('Network is unreachable')
      );

      final service = AuthService(httpClient: mockHttp);
      
      expect(
        () => service.login('test@test.com', 'password'),
        throwsA(isA<OfflineException>()),
      );
    });

    test('retries on timeout', () async {
      var callCount = 0;
      when(mockHttp.get(any)).thenAnswer((_) {
        callCount++;
        if (callCount < 3) {
          return Future.delayed(
            const Duration(seconds: 5),
            () => throw TimeoutException('Request timed out'),
          );
        }
        return Future.value(Response('{"token": "abc"}', 200));
      });

      final service = AuthService(httpClient: mockHttp, retries: 3);
      final result = await service.login('test@test.com', 'password');
      
      expect(result.token, equals('abc'));
      expect(callCount, equals(3));
    });

    test('handles mid-request disconnection', () async {
      when(mockHttp.get(any)).thenThrow(
        SocketException('Connection reset by peer')
      );

      final service = AuthService(httpClient: mockHttp);
      
      expect(
        () => service.login('test@test.com', 'password'),
        throwsA(isA<NetworkException>()),
      );
    });
  });
}
```

## Example: Memory Chaos Test

```dart
void main() {
  group('Memory Chaos Tests', () {
    test('no memory leaks on repeated login/logout', () async {
      final memory = MemoryMonitor();
      
      for (int i = 0; i < 100; i++) {
        await authService.login('user@example.com', 'password');
        await authService.logout();
      }
      
      final memoryGrowth = memory.peak - memory.baseline;
      expect(memoryGrowth, lessThan(20 * 1024 * 1024)); // Less than 20MB growth
    });

    test('survives low memory warning', () async {
      final binding = WidgetsFlutterBinding.ensureInitialized();
      
      // Trigger low memory
      binding.memoryPressure();
      
      // App should still function
      expect(find.byType(HomeScreen), findsOneWidget);
    });
  });
}
```

## Metrics to Track

```
Network Chaos:
├── Success rate under 50% packet loss
├── Recovery time after network restoration
├── Error messages correctness
└── Retry behavior

Memory Chaos:
├── Peak memory under load
├── Memory growth over time
├── GC pauses
└── No OOM errors

Device Chaos:
├── State preservation on rotation
├── Background survival
├── Battery impact
└── Theme transition smoothness

User Chaos:
├── Crash rate with 10 taps/second
├── Concurrent request handling
├── Input validation under load
└── Navigation consistency
```

## Success Criteria

✅ No crashes under any chaos scenario  
✅ Error messages are helpful and clear  
✅ Recovery time < 5 seconds  
✅ Memory leaks: None detected  
✅ Network retry: Works as expected  
✅ State consistency: Always correct  

## When to Run

- Before every major release
- After significant refactoring
- Performance regression suspected
- New chaos scenario discovered
- Critical issue post-mortem

## Success Metrics

✅ Zero unexpected crashes  
✅ Recovery time: < 5 seconds  
✅ Memory stability: < 10MB leak  
✅ All scenarios handled  


# Performance Budget

> **Purpose:** Define measurable performance targets that AI implementation must meet.  
> Link from: `product/prd.md` under "Performance Constraints" section.  
> **Critical:** These are enforced automatically by `flutter_performance_guard.py` hook.

## App Size Budget

### Download Size (Over the Air)
- **Android APK:** 12 MB maximum
- **iOS IPA:** 13 MB maximum
- **Total (both):** 25 MB
- **Measurement:** Run `flutter build apk` and `flutter build ios`
- **If Exceeded:** Build fails. Remove features or optimize assets.

### Installed Size
- **Total on Device:** 50 MB maximum
- **Measurement:** App size after installation
- **If Exceeded:** Build fails. Compress images, remove unused code.

### Asset Size Limits
- **Images:** Max 500 KB per asset (must be compressed)
- **Videos:** Not included in v1
- **Fonts:** 2 fonts maximum per language
- **Total assets:** 10 MB maximum

**Tools to Measure:**
```bash
# APK size
flutter build apk --analyze-size

# iOS size
flutter build ios --analyze-size

# Asset analysis
dart pub global activate devtools
dart devtools
```

---

## Startup Performance

### Cold Start Time
- **Target:** < 3 seconds (Pixel 6 / iPhone 12)
- **Definition:** Time from app tap to first interactive UI
- **Measurement:** Use Performance Profiler in Android Studio or Xcode
- **If Exceeded:** Identify slow initialization code. Defer non-essential init.

### Warm Start Time
- **Target:** < 1 second
- **Definition:** Time from background resumption to interactive
- **Measurement:** Profile app lifecycle
- **If Exceeded:** Optimize state restoration

### Time to First Frame
- **Target:** < 1.5 seconds
- **Definition:** Time to render first visual content
- **Measurement:** Use Dart DevTools timeline

### Time to Interactive
- **Target:** < 2 seconds
- **Definition:** Time app responds to user input
- **Measurement:** Profile user interactions

**Devices to Test On:**
- Mid-range Android (Pixel 5a reference)
- Low-end Android (Pixel 4a reference)
- iPhone 12 (reference)
- iPhone SE (older device test)

---

## Runtime Performance

### Frame Rate (FPS)
- **Target:** 60 FPS minimum
- **Ideal:** 120 FPS on capable devices
- **Jank Threshold:** < 5% of frames drop below 60 FPS
- **Definition of Jank:** Frame takes > 16.6ms to render (1000ms / 60 FPS)
- **Measurement:** Use Performance Profiler in DevTools
- **If Exceeded:** Optimize widget rebuilds. Use RepaintBoundary. Profile hot paths.

### Memory Usage
- **Normal Usage:** < 150 MB RAM
- **Peak Usage:** < 200 MB RAM
- **After GC:** Should return to < 150 MB
- **Measurement:** Use DevTools Memory Profiler
- **If Exceeded:** Check for memory leaks. Profile large allocations.

### Memory Leak Detection
- **Policy:** Zero tolerated memory leaks
- **Tool:** DevTools Memory Profiler
- **Process:** Monitor memory over 5 minutes of normal usage
- **If Detected:** Identify and fix before shipping

### Battery Impact
- **Active Use:** < 5% per hour (backlight at 50%, network active)
- **Idle (backgrounded):** < 0.5% per hour
- **Location Services:** Only when explicitly requested
- **Measurement:** Run for 1 hour, measure battery drain
- **If Exceeded:** Check for background services. Review network requests.

---

## Network Performance

### API Response Time
- **Target:** < 500ms (95th percentile)
- **Slow endpoint:** 500-1000ms (acceptable with loading indicator)
- **Timeout:** 30 seconds (user-initiated requests)
- **Measurement:** Log all network requests in production
- **If Exceeded:** Optimize backend. Cache responses. Show loading state.

### Data Usage
- **Typical Session:** < 1 MB
- **Monthly Budget:** < 10 MB (typical user, 20 sessions/month)
- **Feature Request:** < 500 KB per request
- **Measurement:** Monitor using Dio interceptor or similar
- **If Exceeded:** Compress responses. Paginate data. Cache locally.

### Network Request Count
- **Per User Session:** < 5 requests (minimize round trips)
- **Per Feature Operation:** Batch requests where possible
- **Measurement:** Use DevTools Network tab
- **If Exceeded:** Combine multiple API calls. Batch operations.

### Offline Capability
- **Target:** [Define per feature]
  - Fully offline: 0% network requirement
  - Partially offline: Network required for some features
  - Online-only: Network always required

---

## Build Performance

### Debug Build Time
- **Target:** < 2 minutes (incremental)
- **Target:** < 5 minutes (clean build)
- **Measurement:** `time flutter build apk` (Android) or `time flutter build ios` (iOS)
- **If Exceeded:** Check dependencies. Consider splitting into feature modules.

### Release Build Time
- **Target:** < 5 minutes (incremental)
- **Target:** < 10 minutes (clean build)
- **Measurement:** `time flutter build apk --release`
- **If Exceeded:** Optimize build configuration.

### Test Execution Time
- **Target:** < 2 minutes (all tests)
- **Target:** < 30 seconds (unit tests only)
- **Target:** < 60 seconds (widget tests)
- **Measurement:** `flutter test --coverage`
- **If Exceeded:** Slow tests slow down development. Optimize.

### Hot Reload Time
- **Target:** < 2 seconds
- **Measurement:** Edit code, save file, measure reload time in IDE
- **If Exceeded:** Check for complex providers. Avoid file I/O in hot reload.

---

## Performance by Feature

### Counter Feature Example
```
| Metric | Target | Status |
|--------|--------|--------|
| App size impact | +2 MB | ✅ |
| Startup time impact | +0.2s | ✅ |
| Memory per counter | < 1 MB | ✅ |
| Save operation time | < 100ms | ✅ |
| Load operation time | < 500ms | ✅ |
```

---

## Performance Monitoring

### What to Track in Production

These metrics help identify regressions:

```json
{
  "session_metrics": {
    "app_version": "1.0.0",
    "device_model": "Pixel 6",
    "os_version": "Android 12",
    "cold_start_time": 2800,
    "warm_start_time": 450,
    "session_duration": 300000,
    "memory_peak": 145000,
    "crashes": 0,
    "jank_frames": 0
  }
}
```

### Performance Regressions

**Definition:** Performance metric gets 10% worse compared to previous build.

**Action:** Investigate and fix before releasing.

**Automatic Alert:** Yes (via CI/CD performance comparison)

---

## Performance Testing Checklist

Before shipping each feature:

### Startup Performance
- [ ] Cold start time < 3s
- [ ] Time to interactive < 2s
- [ ] First meaningful paint < 1.5s

### Runtime Performance
- [ ] 60 FPS maintained during scrolling
- [ ] No jank during animations
- [ ] Memory doesn't exceed 150 MB
- [ ] No memory leaks (5 min test)

### Network Performance
- [ ] API responses < 500ms p95
- [ ] Data usage < 1 MB per session
- [ ] Graceful fallback if network fails

### Build Performance
- [ ] Debug build < 2 min (incremental)
- [ ] Release build < 5 min (incremental)
- [ ] All tests complete < 2 min

### App Size
- [ ] APK < 12 MB
- [ ] IPA < 13 MB
- [ ] No unnecessary dependencies

---

## Tools for Performance Testing

### Android
- **Android Profiler:** Built into Android Studio
- **Perfetto:** Trace tool at https://ui.perfetto.dev
- **Baseline Profiles:** For startup optimization

### iOS
- **Instruments:** Built into Xcode
- **Simulator Metrics:** Memory, CPU, battery drain
- **Metal Debugger:** For GPU performance

### Cross-Platform
- **DevTools Timeline:** `flutter pub global activate devtools`
- **DevTools Memory Profiler:** Leak detection
- **DevTools Network Tab:** Network monitoring
- **Firebase Performance Monitoring:** (optional, if Firebase used)

### Continuous Integration
- **GitHub Actions:** Build and performance test every PR
- **Benchmark Tests:** Compare performance over commits
- **Size Tracking:** APK/IPA size over time

---

## Performance Violations & Remediation

### If Performance Budget Is Exceeded

1. **Automatic Block:** Build fails. Merge blocked.
2. **Report Generated:** Shows which metrics exceeded and by how much.
3. **Developer Action:**
   - Analyze root cause (new code? new dependency?)
   - Optimize or remove feature
   - Profile specific slow operations
   - Commit optimizations
4. **Verification:** Re-run build, confirm budget met.
5. **Merge:** Only after performance restored.

### If Performance Degrades Over Time

1. **Monitor:** Track metrics across releases
2. **Alert:** Team notified if trend shows decline
3. **Investigation:** Compare code differences
4. **Preventive:** Add performance tests to catch early
5. **Plan:** Include optimization sprint in next cycle

---

## Optimization Strategies (by Priority)

### High Impact, Low Effort
1. Lazy load screens
2. Cache API responses
3. Defer non-essential initialization
4. Compress images

### Medium Impact, Medium Effort
1. Code splitting by feature
2. Memory pooling for objects
3. Optimize list rendering
4. Remove dead code

### Lower Priority
1. Advanced profiling optimizations
2. Platform-specific tweaks
3. Exotic caching strategies

---

## Related Documents
- **[constraints.md](constraints.md)** — Overall constraints (includes performance)
- **[prd.md](prd.md)** — Links to performance budget
- **[HOW_IT_WORKS.md](../../HOW_IT_WORKS.md)** — How performance_guard.py enforces budgets

---

**Remember:** Performance is not an afterthought. It's enforced from the start by automated hooks.

Budgets are strict to keep the app fast as it grows.


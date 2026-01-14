// Counter State Management Providers
// ===================================
// Riverpod providers for counter feature state

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../data/counter_repository.dart';
import '../models/counter_model.dart';

/// Repository provider - provides access to data layer
final counterRepositoryProvider = Provider<CounterRepository>((ref) {
  return CounterRepository();
});

/// Counter StateNotifier - manages counter value
class CounterNotifier extends StateNotifier<int> {
  CounterNotifier(this.repository) : super(0) {
    _init();
  }

  final CounterRepository repository;

  Future<void> _init() async {
    await repository.init();
    final value = await repository.getCounter();
    state = value;
  }

  /// Increment counter by 1
  Future<void> increment() async {
    final next = state + 1;
    state = next;
    await repository.saveCounter(next);
  }

  /// Decrement counter by 1 (minimum 0)
  Future<void> decrement() async {
    if (state > 0) {
      state--;
      await repository.saveCounter(state);
    }
  }

  /// Reset counter to 0
  Future<void> reset() async {
    state = 0;
    await repository.reset();
  }
}

/// Counter provider - watch current counter value
final counterProvider = StateNotifierProvider<CounterNotifier, int>((ref) {
  final repository = ref.watch(counterRepositoryProvider);
  return CounterNotifier(repository);
});

/// Statistics provider - watch counter statistics
final statisticsProvider = FutureProvider<CounterStatistics>((ref) async {
  final repository = ref.watch(counterRepositoryProvider);
  ref.watch(counterProvider);
  return repository.getStatistics();
});

/// Theme provider - manage light/dark theme (using Flutter's ThemeMode)
final themeProvider = StateProvider<ThemeMode>((ref) {
  return ThemeMode.system;
});

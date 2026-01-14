// Counter Repository
// ==================
// Abstracts local data persistence for counter feature

import 'dart:convert';
import 'package:hive/hive.dart';
import '../models/counter_model.dart';

/// Abstract repository for counter data persistence
abstract class ICounterRepository {
  /// Get current counter value
  Future<int> getCounter();

  /// Save counter value
  Future<void> saveCounter(int value);

  /// Get counter statistics
  Future<CounterStatistics> getStatistics();

  /// Save counter statistics
  Future<void> saveStatistics(CounterStatistics stats);

  /// Reset counter and statistics
  Future<void> reset();

  /// Get counter history
  Future<List<Counter>> getHistory();
}

/// Concrete implementation using Hive local storage
class CounterRepository implements ICounterRepository {
  static const String _counterBoxName = 'counter_box';
  static const String _counterKey = 'counter_value';
  static const String _statisticsKey = 'statistics';
  static const String _historyKey = 'history';

  Box<dynamic>? _box;

  /// Ensure box is open before operations
  Future<void> _ensureBox() async {
    if (_box == null || !_box!.isOpen) {
      _box = await Hive.openBox<dynamic>(_counterBoxName);
    }
  }

  /// Initialize repository
  Future<void> init() async {
    await _ensureBox();
  }

  @override
  Future<int> getCounter() async {
    await _ensureBox();
    return _box!.get(_counterKey, defaultValue: 0) as int;
  }

  @override
  Future<void> saveCounter(int value) async {
    await _ensureBox();
    final prev = _box!.get(_counterKey, defaultValue: 0) as int;
    await _box!.put(_counterKey, value);

    // Get existing history
    final history = await getHistory();

    // Add new entry to history
    final nextId = history.isEmpty
        ? 1
        : history.map((h) => h.id).reduce((a, b) => a > b ? a : b) + 1;
    final entry = Counter(id: nextId, value: value, timestamp: DateTime.now());
    history.add(entry);

    // Persist history as JSON
    await _box!
        .put(_historyKey, jsonEncode(history.map((e) => e.toJson()).toList()));

    // Update statistics
    final currentStats = await getStatistics();
    final maxVal = value > currentStats.maximum ? value : currentStats.maximum;
    final minVal = value < currentStats.minimum ? value : currentStats.minimum;
    final totalIncs = value > prev
        ? currentStats.totalIncrements + (value - prev)
        : currentStats.totalIncrements;
    final totalDecs = value < prev
        ? currentStats.totalDecrements + (prev - value)
        : currentStats.totalDecrements;
    final avg = history.isNotEmpty
        ? history.map((h) => h.value).reduce((a, b) => a + b) / history.length
        : value.toDouble();

    final updated = currentStats.copyWith(
      current: value,
      maximum: maxVal,
      minimum: minVal,
      average: avg,
      totalIncrements: totalIncs,
      totalDecrements: totalDecs,
    );
    await saveStatistics(updated);
  }

  @override
  Future<CounterStatistics> getStatistics() async {
    await _ensureBox();
    final raw = _box!.get(_statisticsKey);
    if (raw == null) {
      final counter = await getCounter();
      return CounterStatistics(
        current: counter,
        maximum: counter,
        minimum: counter,
        average: counter.toDouble(),
        totalIncrements: 0,
        totalDecrements: 0,
        sessionStart: DateTime.now(),
      );
    }
    return CounterStatistics.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  }

  @override
  Future<void> saveStatistics(CounterStatistics stats) async {
    await _ensureBox();
    await _box!.put(_statisticsKey, jsonEncode(stats.toJson()));
  }

  @override
  Future<void> reset() async {
    await _ensureBox();
    await _box!.delete(_counterKey);
    await _box!.delete(_statisticsKey);
    await _box!.delete(_historyKey);
  }

  @override
  Future<List<Counter>> getHistory() async {
    await _ensureBox();
    final raw = _box!.get(_historyKey);
    if (raw == null) return <Counter>[];
    try {
      final list =
          (jsonDecode(raw) as List<dynamic>).cast<Map<String, dynamic>>();
      return list.map((m) => Counter.fromJson(m)).toList();
    } catch (e) {
      return <Counter>[];
    }
  }
}

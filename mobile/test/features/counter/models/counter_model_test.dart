import 'package:flutter_test/flutter_test.dart';

import '../../../../lib/features/counter/models/counter_model.dart';

void main() {
  group('Counter Model', () {
    test('Counter can be created with values', () {
      final now = DateTime.now();
      final counter = Counter(id: 1, value: 5, timestamp: now);

      expect(counter.id, 1);
      expect(counter.value, 5);
      expect(counter.timestamp, now);
    });

    test('Counter copyWith creates new instance with updated values', () {
      final now = DateTime.now();
      final counter = Counter(id: 1, value: 5, timestamp: now);
      final updated = counter.copyWith(value: 10);

      expect(updated.value, 10);
      expect(updated.id, 1);
      expect(updated.timestamp, now);
    });

    test('Counter JSON serialization works correctly', () {
      final counter =
          Counter(id: 1, value: 42, timestamp: DateTime(2026, 1, 13));
      final json = counter.toJson();

      expect(json['id'], 1);
      expect(json['value'], 42);
      expect(json['timestamp'], '2026-01-13T00:00:00.000');
    });

    test('Counter fromJson deserializes correctly', () {
      final json = {
        'id': 1,
        'value': 42,
        'timestamp': '2026-01-13T00:00:00.000Z',
      };
      final counter = Counter.fromJson(json);

      expect(counter.id, 1);
      expect(counter.value, 42);
    });

    test('toString returns readable format', () {
      final counter =
          Counter(id: 1, value: 5, timestamp: DateTime(2026, 1, 13));
      final str = counter.toString();

      expect(str, contains('Counter'));
      expect(str, contains('id: 1'));
      expect(str, contains('value: 5'));
    });
  });

  group('CounterStatistics Model', () {
    test('CounterStatistics can be created with all values', () {
      final now = DateTime.now();
      final stats = CounterStatistics(
        current: 10,
        maximum: 15,
        minimum: 0,
        average: 7.5,
        totalIncrements: 20,
        totalDecrements: 10,
        sessionStart: now,
      );

      expect(stats.current, 10);
      expect(stats.maximum, 15);
      expect(stats.minimum, 0);
      expect(stats.average, 7.5);
      expect(stats.totalIncrements, 20);
      expect(stats.totalDecrements, 10);
    });

    test('CounterStatistics copyWith updates values correctly', () {
      final now = DateTime.now();
      final stats = CounterStatistics(
        current: 10,
        maximum: 15,
        minimum: 0,
        average: 7.5,
        totalIncrements: 20,
        totalDecrements: 10,
        sessionStart: now,
      );
      final updated = stats.copyWith(current: 12, maximum: 20);

      expect(updated.current, 12);
      expect(updated.maximum, 20);
      expect(updated.minimum, 0);
      expect(updated.totalIncrements, 20);
    });

    test('CounterStatistics JSON serialization works correctly', () {
      final stats = CounterStatistics(
        current: 10,
        maximum: 15,
        minimum: 0,
        average: 7.5,
        totalIncrements: 20,
        totalDecrements: 10,
        sessionStart: DateTime(2026, 1, 13),
      );
      final json = stats.toJson();

      expect(json['current'], 10);
      expect(json['maximum'], 15);
      expect(json['minimum'], 0);
      expect(json['average'], 7.5);
      expect(json['totalIncrements'], 20);
      expect(json['totalDecrements'], 10);
    });

    test('CounterStatistics fromJson deserializes correctly', () {
      final json = {
        'current': 10,
        'maximum': 15,
        'minimum': 0,
        'average': 7.5,
        'totalIncrements': 20,
        'totalDecrements': 10,
        'sessionStart': '2026-01-13T00:00:00.000Z',
      };
      final stats = CounterStatistics.fromJson(json);

      expect(stats.current, 10);
      expect(stats.maximum, 15);
      expect(stats.minimum, 0);
      expect(stats.average, 7.5);
      expect(stats.totalIncrements, 20);
      expect(stats.totalDecrements, 10);
    });
  });
}

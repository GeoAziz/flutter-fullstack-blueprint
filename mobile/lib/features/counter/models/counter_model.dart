// Counter Models
// ============
// Defines data structures for the counter feature

// Counter model
class Counter {
  final int id;
  final int value;
  final DateTime timestamp;

  Counter({
    required this.id,
    required this.value,
    required this.timestamp,
  });

  Counter copyWith({
    int? id,
    int? value,
    DateTime? timestamp,
  }) {
    return Counter(
      id: id ?? this.id,
      value: value ?? this.value,
      timestamp: timestamp ?? this.timestamp,
    );
  }

  @override
  String toString() => 'Counter(id: $id, value: $value, timestamp: $timestamp)';

  Map<String, dynamic> toJson() => {
        'id': id,
        'value': value,
        'timestamp': timestamp.toIso8601String(),
      };

  factory Counter.fromJson(Map<String, dynamic> json) => Counter(
        id: json['id'],
        value: json['value'],
        timestamp: DateTime.parse(json['timestamp']),
      );
}

// Statistics model
class CounterStatistics {
  final int current;
  final int maximum;
  final int minimum;
  final double average;
  final int totalIncrements;
  final int totalDecrements;
  final DateTime sessionStart;

  CounterStatistics({
    required this.current,
    required this.maximum,
    required this.minimum,
    required this.average,
    required this.totalIncrements,
    required this.totalDecrements,
    required this.sessionStart,
  });

  CounterStatistics copyWith({
    int? current,
    int? maximum,
    int? minimum,
    double? average,
    int? totalIncrements,
    int? totalDecrements,
    DateTime? sessionStart,
  }) {
    return CounterStatistics(
      current: current ?? this.current,
      maximum: maximum ?? this.maximum,
      minimum: minimum ?? this.minimum,
      average: average ?? this.average,
      totalIncrements: totalIncrements ?? this.totalIncrements,
      totalDecrements: totalDecrements ?? this.totalDecrements,
      sessionStart: sessionStart ?? this.sessionStart,
    );
  }

  @override
  String toString() =>
      'CounterStatistics(current: $current, max: $maximum, min: $minimum, avg: $average, incs: $totalIncrements, decs: $totalDecrements)';

  Map<String, dynamic> toJson() => {
        'current': current,
        'maximum': maximum,
        'minimum': minimum,
        'average': average,
        'totalIncrements': totalIncrements,
        'totalDecrements': totalDecrements,
        'sessionStart': sessionStart.toIso8601String(),
      };

  factory CounterStatistics.fromJson(Map<String, dynamic> json) =>
      CounterStatistics(
        current: json['current'] as int,
        maximum: json['maximum'] as int,
        minimum: json['minimum'] as int,
        average: (json['average'] as num).toDouble(),
        totalIncrements: json['totalIncrements'] as int,
        totalDecrements: json['totalDecrements'] as int,
        sessionStart: DateTime.parse(json['sessionStart'] as String),
      );
}

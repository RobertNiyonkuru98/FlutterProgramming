// test/task_logic_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:task_creation_tests/task.dart';
import 'package:task_creation_tests/task_logic.dart';

void main() {
  group('countCompleted', () {
    test('returns 0 for an empty list', () {
      expect(countCompleted([]), 0);
    });

    test('counts only tasks marked done', () {
      final tasks = [
        const Task(id: '1', title: 'A', isDone: true),
        const Task(id: '2', title: 'B', isDone: false),
        const Task(id: '3', title: 'C', isDone: true),
      ];

      expect(countCompleted(tasks), 2);
    });
  });

  group('markDone', () {
    test('marks only the task with the matching id', () {
      final tasks = [
        const Task(id: '1', title: 'A'),
        const Task(id: '2', title: 'B'),
      ];

      final result = markDone(tasks, '2');

      // The critical assertion — this is the exact bug I shipped.
      // A naive implementation that filters on the wrong field
      // would mark task '1' done instead, or both, and this
      // test would fail immediately instead of surfacing in
      // a user's bug report three weeks later.
      expect(result.firstWhere((t) => t.id == '1').isDone, false);
      expect(result.firstWhere((t) => t.id == '2').isDone, true);
    });

    test('returns an unchanged list if the id does not exist', () {
      final tasks = [const Task(id: '1', title: 'A')];
      final result = markDone(tasks, 'nonexistent');

      expect(result.first.isDone, false);
    });
  });
}
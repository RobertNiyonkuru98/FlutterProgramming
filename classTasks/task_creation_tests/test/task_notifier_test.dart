// test/task_notifier_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';
import 'package:task_creation_tests/task.dart';
import 'package:task_creation_tests/task_notifier.dart';
import 'package:task_creation_tests/task_repository.dart';

class MockTaskRepository extends Mock implements TaskRepository {}

void main() {
  late MockTaskRepository repository;
  late TaskNotifier notifier;

  setUp(() {
    repository = MockTaskRepository();
    notifier = TaskNotifier(repository);
  });

  group('load', () {
    test('fetches tasks successfully and updates state', () async {
      final tasks = [
        const Task(id: '1', title: 'Task 1', isDone: false),
        const Task(id: '2', title: 'Task 2', isDone: true),
      ];

      when(() => repository.fetchTasks()).thenAnswer((_) async => tasks);

      await notifier.load();

      expect(notifier.isLoading, false);
      expect(notifier.error, isNull);
      expect(notifier.tasks, tasks);
      expect(notifier.completedCount, 1);
      verify(() => repository.fetchTasks()).called(1);
    });

    test('sets error message when repository fails', () async {
      when(() => repository.fetchTasks()).thenThrow(Exception('Network error'));

      await notifier.load();

      expect(notifier.isLoading, false);
      expect(notifier.error, 'Failed to load tasks. Please try again.');
      expect(notifier.tasks, isEmpty);
    });
  });

  group('complete', () {
    test('optimistically marks task done and calls repository', () async {
      final initialTasks = [
        const Task(id: '1', title: 'Task 1', isDone: false),
        const Task(id: '2', title: 'Task 2', isDone: false),
      ];

      when(() => repository.fetchTasks()).thenAnswer((_) async => initialTasks);
      when(() => repository.setTaskDone('1', true)).thenAnswer((_) async {});

      await notifier.load();
      await notifier.complete('1');

      expect(notifier.tasks.firstWhere((t) => t.id == '1').isDone, true);
      expect(notifier.completedCount, 1);
      verify(() => repository.setTaskDone('1', true)).called(1);
    });

    test('rolls back optimistic update when repository call fails', () async {
      final initialTasks = [
        const Task(id: '1', title: 'Task 1', isDone: false),
      ];

      when(() => repository.fetchTasks()).thenAnswer((_) async => initialTasks);
      when(() => repository.setTaskDone('1', true)).thenThrow(Exception('Server error'));

      await notifier.load();
      await notifier.complete('1');

      // Assert rollback
      expect(notifier.tasks.firstWhere((t) => t.id == '1').isDone, false);
      expect(notifier.completedCount, 0);
    });
  });
}


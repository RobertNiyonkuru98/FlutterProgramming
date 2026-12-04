// test/task_screen_test.dart
import 'dart:async';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';
import 'package:task_creation_tests/task.dart';
import 'package:task_creation_tests/task_notifier.dart';
import 'package:task_creation_tests/task_repository.dart';
import 'package:task_creation_tests/task_screen.dart';

class MockTaskRepository extends Mock implements TaskRepository {}

void main() {
  late MockTaskRepository repository;

  setUp(() {
    repository = MockTaskRepository();
  });

  Widget createSubject(TaskNotifier notifier) {
    return MaterialApp(
      home: TaskScreen(notifier: notifier),
    );
  }

  group('TaskScreen Widget Tests', () {
    testWidgets('shows a loading indicator while fetching', (tester) async {
      final completer = Completer<List<Task>>();
      when(() => repository.fetchTasks()).thenAnswer((_) => completer.future);

      final notifier = TaskNotifier(repository);
      await tester.pumpWidget(createSubject(notifier));

      // Use pump() rather than pumpAndSettle() because the progress spinner is an infinite animation
      await tester.pump();

      expect(find.byType(CircularProgressIndicator), findsOneWidget);
    });

    testWidgets('renders the list of tasks when fetch completes', (tester) async {
      final tasks = [
        const Task(id: '1', title: 'Buy milk', isDone: false),
        const Task(id: '2', title: 'Write tests', isDone: true),
      ];
      when(() => repository.fetchTasks()).thenAnswer((_) async => tasks);

      final notifier = TaskNotifier(repository);
      await tester.pumpWidget(createSubject(notifier));
      await tester.pumpAndSettle();

      expect(find.text('Tasks (1 done)'), findsOneWidget);
      expect(find.text('Buy milk'), findsOneWidget);
      expect(find.text('Write tests'), findsOneWidget);
      expect(find.byType(CheckboxListTile), findsNWidgets(2));
    });

    testWidgets('renders error message and retry button on failure', (tester) async {
      when(() => repository.fetchTasks()).thenThrow(Exception('Server error'));

      final notifier = TaskNotifier(repository);
      await tester.pumpWidget(createSubject(notifier));
      await tester.pumpAndSettle();

      expect(find.text('Failed to load tasks. Please try again.'), findsOneWidget);
      expect(find.text('Retry'), findsOneWidget);

      // Now stub success and tap retry
      when(() => repository.fetchTasks()).thenAnswer(
        (_) async => [const Task(id: '1', title: 'Recovered task')],
      );

      await tester.tap(find.text('Retry'));
      await tester.pumpAndSettle();

      expect(find.text('Recovered task'), findsOneWidget);
      expect(find.byType(CircularProgressIndicator), findsNothing);
    });

    testWidgets('tapping an incomplete task checkbox marks it completed', (tester) async {
      final tasks = [
        const Task(id: '1', title: 'Buy milk', isDone: false),
      ];
      when(() => repository.fetchTasks()).thenAnswer((_) async => tasks);
      when(() => repository.setTaskDone('1', true)).thenAnswer((_) async {});

      final notifier = TaskNotifier(repository);
      await tester.pumpWidget(createSubject(notifier));
      await tester.pumpAndSettle();

      expect(find.text('Tasks (0 done)'), findsOneWidget);

      await tester.tap(find.byKey(const ValueKey('1')));
      await tester.pumpAndSettle();

      verify(() => repository.setTaskDone('1', true)).called(1);
      expect(find.text('Tasks (1 done)'), findsOneWidget);
    });
  });
}


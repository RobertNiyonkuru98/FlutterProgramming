// integration_test/app_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:task_creation_tests/main.dart';
import 'package:task_creation_tests/task_notifier.dart';

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  testWidgets('End-to-end task completion user journey', (tester) async {
    final repository = InMemoryTaskRepository();
    final notifier = TaskNotifier(repository);

    await tester.pumpWidget(MyApp(notifier: notifier));
    await tester.pumpAndSettle();

    // 1. Initial State: 1 task is already done ('Write Flutter unit tests')
    expect(find.text('Tasks (1 done)'), findsOneWidget);
    expect(find.text('Buy milk, eggs, and bread'), findsOneWidget);

    // 2. Tap the incomplete task to mark it done
    final firstTaskFinder = find.byKey(const ValueKey('1'));
    expect(firstTaskFinder, findsOneWidget);

    await tester.tap(firstTaskFinder);
    await tester.pumpAndSettle();

    // 3. Assert UI updates to reflect 2 tasks done
    expect(find.text('Tasks (2 done)'), findsOneWidget);
  });
}


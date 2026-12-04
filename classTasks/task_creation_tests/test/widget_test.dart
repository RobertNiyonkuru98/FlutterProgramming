import 'package:flutter_test/flutter_test.dart';
import 'package:task_creation_tests/main.dart';
import 'package:task_creation_tests/task_notifier.dart';

void main() {
  testWidgets('MyApp loads and displays TaskScreen smoke test', (WidgetTester tester) async {
    final repository = InMemoryTaskRepository();
    final notifier = TaskNotifier(repository);

    await tester.pumpWidget(MyApp(notifier: notifier));
    await tester.pumpAndSettle();

    expect(find.text('Tasks (1 done)'), findsOneWidget);
    expect(find.text('Buy milk, eggs, and bread'), findsOneWidget);
  });
}

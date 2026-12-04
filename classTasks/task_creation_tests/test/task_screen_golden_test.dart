// test/task_screen_golden_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:golden_toolkit/golden_toolkit.dart';
import 'package:mocktail/mocktail.dart';
import 'package:task_creation_tests/task.dart';
import 'package:task_creation_tests/task_notifier.dart';
import 'package:task_creation_tests/task_repository.dart';
import 'package:task_creation_tests/task_screen.dart';

class MockTaskRepository extends Mock implements TaskRepository {}

void main() {
  setUpAll(() async {
    await loadAppFonts();
  });

  testGoldens('TaskScreen renders across devices', (tester) async {
    final repository = MockTaskRepository();
    when(() => repository.fetchTasks()).thenAnswer(
      (_) async => const [
        Task(id: '1', title: 'Buy milk, eggs, and bread', isDone: false),
        Task(id: '2', title: 'Write unit and widget tests', isDone: true),
      ],
    );

    final notifier = TaskNotifier(repository);

    final builder = DeviceBuilder()
      ..overrideDevicesForAllScenarios(devices: [
        Device.phone,
        Device.tabletPortrait,
      ])
      ..addScenario(
        name: 'TaskScreen loaded state',
        widget: TaskScreen(notifier: notifier),
      );

    await tester.pumpDeviceBuilder(builder);
    await screenMatchesGolden(tester, 'task_screen_loaded');
  });
}

import 'package:flutter/material.dart';
import 'task.dart';
import 'task_repository.dart';
import 'task_notifier.dart';
import 'task_screen.dart';

class InMemoryTaskRepository implements TaskRepository {
  List<Task> _tasks = [
    const Task(id: '1', title: 'Buy milk, eggs, and bread', isDone: false),
    const Task(id: '2', title: 'Write Flutter unit tests', isDone: true),
    const Task(id: '3', title: 'Implement widget and golden tests', isDone: false),
  ];

  @override
  Future<List<Task>> fetchTasks() async {
    await Future.delayed(const Duration(milliseconds: 300));
    return List.from(_tasks);
  }

  @override
  Future<void> setTaskDone(String id, bool isDone) async {
    await Future.delayed(const Duration(milliseconds: 200));
    _tasks = _tasks.map((t) => t.id == id ? t.copyWith(isDone: isDone) : t).toList();
  }
}

void main() {
  final repository = InMemoryTaskRepository();
  final notifier = TaskNotifier(repository);

  runApp(MyApp(notifier: notifier));
}

class MyApp extends StatelessWidget {
  const MyApp({super.key, required this.notifier});

  final TaskNotifier notifier;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Task Tests Demo',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.blue),
        useMaterial3: true,
      ),
      home: TaskScreen(notifier: notifier),
    );
  }
}

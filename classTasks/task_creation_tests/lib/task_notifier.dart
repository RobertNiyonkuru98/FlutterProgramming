// lib/task_notifier.dart
import 'package:flutter/foundation.dart';
import 'task.dart';
import 'task_repository.dart';
import 'task_logic.dart';

class TaskNotifier extends ChangeNotifier {
  TaskNotifier(this._repository);
  final TaskRepository _repository;

  List<Task> _tasks = [];
  bool isLoading = false;
  String? error;

  List<Task> get tasks => _tasks;
  int get completedCount => countCompleted(_tasks);

  Future<void> load() async {
    isLoading = true;
    error = null;
    notifyListeners();

    try {
      _tasks = await _repository.fetchTasks();
    } catch (_) {
      error = 'Failed to load tasks. Please try again.';
    }

    isLoading = false;
    notifyListeners();
  }

  Future<void> complete(String id) async {
    final previous = _tasks;
    _tasks = markDone(_tasks, id); // optimistic update
    notifyListeners();

    try {
      await _repository.setTaskDone(id, true);
    } catch (_) {
      _tasks = previous; // roll back on failure
      notifyListeners();
    }
  }
}

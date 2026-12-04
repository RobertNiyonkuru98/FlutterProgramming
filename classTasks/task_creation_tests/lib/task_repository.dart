// lib/task_repository.dart
import 'task.dart';

abstract class TaskRepository {
  Future<List<Task>> fetchTasks();
  Future<void> setTaskDone(String id, bool isDone);
}

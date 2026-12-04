// lib/task_logic.dart
import 'task.dart';

/// The bug I actually shipped: this used to filter on the wrong
/// field when a task list contained tasks from more than one list,
/// silently completing a task in the wrong place. A single unit
/// test on this function would have caught it before it shipped.
int countCompleted(List<Task> tasks) =>
    tasks.where((t) => t.isDone).length;

List<Task> markDone(List<Task> tasks, String id) => tasks
    .map((t) => t.id == id ? t.copyWith(isDone: true) : t)
    .toList();

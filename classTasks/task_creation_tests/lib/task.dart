class Task {
  const Task({required this.id, required this.title, this.isDone = false});

  final String id;
  final String title;
  final bool isDone;

  Task copyWith({bool? isDone}) =>
      Task(id: id, title: title, isDone: isDone ?? this.isDone);
}
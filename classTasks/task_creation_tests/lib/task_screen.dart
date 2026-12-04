// lib/task_screen.dart
import 'package:flutter/material.dart';
import 'task_notifier.dart';

class TaskScreen extends StatefulWidget {
  const TaskScreen({super.key, required this.notifier});
  final TaskNotifier notifier;

  @override
  State<TaskScreen> createState() => _TaskScreenState();
}

class _TaskScreenState extends State<TaskScreen> {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      widget.notifier.load();
    });
  }

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: widget.notifier,
      builder: (context, _) {
        final notifier = widget.notifier;

        return Scaffold(
          appBar: AppBar(title: Text('Tasks (${notifier.completedCount} done)')),
          body: notifier.isLoading
              ? const Center(child: CircularProgressIndicator())
              : notifier.error != null
                  ? Center(
                      child: Column(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          Text(notifier.error!),
                          const SizedBox(height: 8),
                          ElevatedButton(
                            onPressed: notifier.load,
                            child: const Text('Retry'),
                          ),
                        ],
                      ),
                    )
                  : ListView(
                      children: notifier.tasks
                          .map((task) => CheckboxListTile(
                                key: ValueKey(task.id),
                                title: Text(task.title),
                                value: task.isDone,
                                onChanged: task.isDone
                                    ? null
                                    : (_) => notifier.complete(task.id),
                              ))
                          .toList(),
                    ),
        );
      },
    );
  }
}

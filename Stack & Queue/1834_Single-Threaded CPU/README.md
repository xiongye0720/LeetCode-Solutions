# Approach and Correctness

First, sort the tasks by arrival time. `pending` collects tasks that arrive at the same time, and `ops` stores tasks that have arrived but have not yet started. `task.__lt__` compares the original execution time `duration` first, then the original index `index` if the durations are equal, ensuring that the heap top follows the scheduling rules.

Whenever a later arrival time is encountered, the code first pushes the previous batch in `pending` onto the heap, then simulates the `gapTime` between the two arrival times. A task is selected from the heap only when `runNode` is empty. If the task is unfinished, the code reduces `remTime` and keeps `runNode`. Another task is selected only after the current one finishes, ensuring that newly arriving tasks cannot preempt the running task.

All tasks arriving at the same time are collected before they participate in scheduling, so each selection considers all available tasks. After all tasks have arrived, the code pushes the last batch onto the heap, finishes any remaining task in `runNode`, and then takes all waiting tasks in heap order. Since the CPU executes tasks sequentially without preemption, the completion order in `done` is also the order in which tasks start. Flattening `done` produces `ans`.

# Complexity

Let `n` be the number of tasks.

- **Time Complexity:** `O(n log n)`. Sorting and pushing each task onto the heap once and popping it once dominate the running time. Between consecutive arrival times, an unfinished task's remaining time is updated at most once. These updates take `O(n)` time in total.
- **Auxiliary Space Complexity:** `O(n)`. The space is used for the sorted tasks, task objects, the waiting heap, and the intermediate result `done`.
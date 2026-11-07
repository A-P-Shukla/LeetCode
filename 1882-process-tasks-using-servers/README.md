# 1882. Process Tasks Using Servers

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Heap (Priority Queue) |
| Date | November 07, 2026 |
| LeetCode Link | [https://leetcode.com/problems/process-tasks-using-servers/](https://leetcode.com/problems/process-tasks-using-servers/) |

## Intuition

Tasks arrive at time `j` (0-indexed) and must be assigned to the lightest available server (breaking ties by index). If no server is free, we wait for the earliest one to finish.

**Two-heap approach:**
- `idle` min-heap ordered by `(weight, index)` — holds servers currently free.
- `busy` min-heap ordered by `(finish_time, weight, index)` — holds servers currently processing a task.

For each task `j`:
1. Release all servers from `busy` whose finish time ≤ `j` back into `idle`.
2. If `idle` is non-empty, pop the best server, record its index as the answer, and push it onto `busy` with finish time `j + tasks[j]`.
3. If `idle` is empty, pop the server that finishes soonest from `busy`, record its index, and re-push it with the new finish time `busy.top()[0] + tasks[j]` (it starts the task as soon as it is free, not necessarily at time `j`).

The key detail in step 3 is that the new finish time is `w + tasks[j]`, not `j + tasks[j]`, because the task starts at the server's earliest available moment `w`, not at the nominal arrival time `j`.

## Complexity Analysis

- **Time Complexity:** $O((m + n) \log n)$ — each of the `m` tasks triggers at most one push and one pop on each heap; both heaps have at most `n` entries.
- **Space Complexity:** $O(n + m)$ — the two heaps hold at most `n` entries combined, and the answer array holds `m` values.

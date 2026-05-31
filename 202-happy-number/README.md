# 202. Happy Number

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Hash Table, Math, Two Pointers |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/happy-number/](https://leetcode.com/problems/happy-number/) |

## Intuition

Repeatedly applying the digit-square-sum function either:
1. Reaches **1** (the number is happy), or
2. Enters an **infinite cycle** that never reaches 1 (the number is unhappy).

It can be proven that for any unhappy number, the sequence eventually enters the cycle `4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4 → ...`. So the sequence never diverges to infinity.

**Approach 1 — Hash Set:** Store every seen value; if we see a repeat before reaching 1, it's a cycle. $O(n)$ space.

**Approach 2 — Floyd's Cycle Detection (used here):** Treat the sequence as a linked list where each node's "next" is the digit-square-sum. A cycle in the sequence corresponds to a cycle in this implicit linked list. Floyd's slow/fast pointer algorithm detects it in $O(1)$ space:
- `slow` applies the function once per step.
- `fast` applies it twice per step.
- If `fast == 1`, the number is happy.
- If `slow == fast` (before reaching 1), a cycle was detected — unhappy.

This is the same Floyd's algorithm used in problems 141, 142, and 287 — demonstrating how cycle detection generalises beyond linked lists.

## Complexity Analysis

- **Time Complexity:** $O(\log n)$ per step (digit extraction), $O(\log n)$ total steps to reach 1 or detect a cycle.
- **Space Complexity:** $O(1)$ — only two integer variables.

# 142. Linked List Cycle II

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Hash Table, Linked List, Two Pointers |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/linked-list-cycle-ii/](https://leetcode.com/problems/linked-list-cycle-ii/) |

## Intuition

**Floyd's algorithm** in two phases finds the cycle entry node in $O(n)$ time and $O(1)$ space.

**Phase 1 — Find the meeting point:**
Run slow (1 step) and fast (2 steps) until they meet inside the cycle. This is identical to problem 141.

**Phase 2 — Find the cycle entry (mathematical proof):**
Let:
- $F$ = distance from head to cycle entry
- $C$ = cycle length
- $a$ = distance from cycle entry to meeting point (measured along the cycle)

When they meet:
- `slow` has travelled $F + a$
- `fast` has travelled $F + a + kC$ for some integer $k \geq 1$ (fast lapped slow)
- Since fast travels twice as far: $2(F + a) = F + a + kC$, giving $F + a = kC$, so $F = kC - a$

This means: starting one pointer at the **head** and one at the **meeting point**, both advancing one step at a time, they will meet after exactly $F$ steps — at the cycle entry. The meeting-point pointer travels $kC - a$ steps along the cycle, which lands it at the entry.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — Phase 1 takes at most $O(n)$ steps; Phase 2 takes at most $F \leq n$ steps.
- **Space Complexity:** $O(1)$ — only pointer variables, no hash set.

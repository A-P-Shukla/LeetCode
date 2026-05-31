# 141. Linked List Cycle

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Hash Table, Linked List, Two Pointers |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/linked-list-cycle/](https://leetcode.com/problems/linked-list-cycle/) |

## Intuition

**Floyd's Cycle Detection Algorithm** (also called the "tortoise and hare" algorithm) detects a cycle using two pointers and $O(1)$ space — no hash set needed.

**How it works:**
- `slow` advances one node per step.
- `fast` advances two nodes per step.

If there is **no cycle**, `fast` will reach the end of the list (`null`) and we return false.

If there **is a cycle**, both pointers will eventually be inside the cycle. Once inside, `fast` gains one step on `slow` per iteration (since it moves 2 vs 1). The cycle has some length $C$, so `fast` will lap `slow` after at most $C$ iterations — they must meet.

**Why $O(1)$ space matters:** The hash-set approach (store visited node addresses, return true if seen again) is $O(n)$ space. Floyd's algorithm detects the cycle purely through pointer arithmetic.

**Contrast with problem 142:** This problem only asks *whether* a cycle exists. Problem 142 asks *where* it starts, requiring the second phase of Floyd's algorithm.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — in the worst case, `fast` traverses the list once before meeting `slow` inside the cycle.
- **Space Complexity:** $O(1)$ — only two pointer variables.

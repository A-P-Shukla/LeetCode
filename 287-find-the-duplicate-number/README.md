# 287. Find the Duplicate Number

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Two Pointers, Binary Search, Bit Manipulation |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/find-the-duplicate-number/](https://leetcode.com/problems/find-the-duplicate-number/) |

## Intuition

The constraints are strict: $O(n)$ time, $O(1)$ space, and the array must not be modified. This rules out sorting, a separate hash set, and marking visited indices by negation.

**Array-as-linked-list reduction:**
Interpret the array as an implicit linked list where node `i` has `next = nums[i]`. Since all values are in `[1, n]`, every index has a valid next pointer — no node points out of bounds. Since one value is duplicated, two different indices point to the same next node, which creates a cycle. The duplicate value is the **entry point** of that cycle.

This reduces the problem exactly to **Floyd's cycle detection** from problems 141 and 142:

- **Phase 1:** Run `slow = nums[slow]` and `fast = nums[nums[fast]]` until they meet inside the cycle.
- **Phase 2:** Reset `slow` to `nums[0]` (the head). Advance both pointers one step at a time until they meet — the meeting point is the cycle entry, which is the duplicate.

**Why the mathematical proof from 142 applies directly:** The distances are identical — $F$ (head to cycle entry) equals $kC - a$ (meeting point back to entry), so the two pointers meet at the entry after $F$ steps.

**Why we cannot use index 0 as the head:** `nums[0]` is always the start since values are in `[1, n]`, meaning index 0 is never pointed to by any other index — it's a guaranteed entry point with no incoming edges, just like a linked list head.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — Phase 1 and Phase 2 each take at most $O(n)$ steps.
- **Space Complexity:** $O(1)$ — only two pointer variables; the array is not modified.

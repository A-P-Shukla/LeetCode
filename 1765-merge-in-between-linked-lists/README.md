# 1765. Merge In Between Linked Lists

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List |
| Date | July 14, 2026 |
| LeetCode Link | [https://leetcode.com/problems/merge-in-between-linked-lists/](https://leetcode.com/problems/merge-in-between-linked-lists/) |

## Intuition

We need to splice `list2` into `list1` by replacing nodes at indices `a` through `b` (inclusive). Three pointer positions matter: the node just before index `a` (call it `ath`), the node at index `b` (call it `bth`), and the tail of `list2`.

**Approach:**
- Walk `ath` to the node at index `a - 1` and `bth` to the node at index `b`.
- Walk `temp` to the tail of `list2`.
- Connect: `ath->next = list2` (attach the start of `list2` right after `ath`) and `temp->next = bth->next` (attach whatever came after `bth` to the end of `list2`).

Nodes `a` through `b` in `list1` are simply bypassed — no explicit deletion is needed since C++ does not require it for the judge.

## Complexity Analysis

- **Time Complexity:** $O(n + m)$ — one traversal over `list1` up to index `b`, plus a full traversal of `list2` to find its tail.
- **Space Complexity:** $O(1)$ extra — only a constant number of pointers are used.

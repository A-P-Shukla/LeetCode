# 2573. Remove Nodes From Linked List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Stack, Monotonic Stack |
| Date | July 15, 2026 |
| LeetCode Link | [https://leetcode.com/problems/remove-nodes-from-linked-list/](https://leetcode.com/problems/remove-nodes-from-linked-list/) |

## Intuition

A node should be removed if any node to its right has a strictly greater value. Processing left-to-right makes this look-ahead awkward, but traversing right-to-left makes it trivial: maintain a running maximum as you go, and keep only nodes whose value is ≥ the maximum seen so far.

**Stack-based approach:**
1. Push every node onto a stack — this reverses the traversal order so the rightmost node comes off first.
2. Pop the first node; it is always kept (nothing to its right). Record its value as `maxVal` and start building the result list from the front.
3. For each subsequent pop, if `curr->val < maxVal`, discard it. Otherwise prepend it to the result list and update `maxVal`.

Prepending naturally reconstructs the list in the original left-to-right order.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass to push all nodes, one pass to pop and filter.
- **Space Complexity:** $O(n)$ — the stack holds all $n$ nodes.

# 206. Reverse Linked List

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Linked List, Recursion |
| Date | July 14, 2026 |
| LeetCode Link | [https://leetcode.com/problems/reverse-linked-list/](https://leetcode.com/problems/reverse-linked-list/) |

## Intuition

The solution uses **recursion** to reverse the list. The key insight is that `reverseList(head->next)` returns the new head of the reversed tail, and after that call returns, `head->next` still points to the original second node — which is now the last node of the reversed tail.

**How it works:**
- Base case: a `null` or single-node list is already reversed; return it.
- Recurse on `head->next`, getting `last` (the new head of the full reversed list).
- `head->next->next = head` — the node that was second now points back to `head`.
- `head->next = nullptr` — `head` becomes the new tail.
- Return `last` (the new head) up the call stack unchanged.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one recursive call per node.
- **Space Complexity:** $O(n)$ — the call stack holds $n$ frames.

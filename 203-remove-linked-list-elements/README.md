# 203. Remove Linked List Elements

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Linked List, Recursion |
| Date | July 17, 2026 |
| LeetCode Link | [https://leetcode.com/problems/remove-linked-list-elements/](https://leetcode.com/problems/remove-linked-list-elements/) |

## Intuition

The solution removes all nodes equal to `val` in two phases to handle both the head and body of the list simply.

**Phase 1 — advance past matching head nodes:** While `head` exists and `head->val == val`, advance `head = head->next`. This handles multiple leading nodes that need removal without needing a dummy node.

**Phase 2 — remove matching body nodes:** Walk `curr` and `curr->next` together. When `curr->next->val == val`, bypass it by setting `curr->next = curr->next->next`. Otherwise, advance `curr`. This removes all interior and tail nodes that match.

No dummy node is needed because the head is handled separately before the main loop.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each node is visited once.
- **Space Complexity:** $O(1)$ — only pointer variables, no extra nodes.

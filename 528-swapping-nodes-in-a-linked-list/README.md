# 528. Swapping Nodes in a Linked List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Two Pointers |
| Date | July 10, 2026 |
| LeetCode Link | [https://leetcode.com/problems/swapping-nodes-in-a-linked-list/](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/) |

## Intuition

The problem asks to swap the values (not the nodes) of the k-th node from the beginning and the k-th node from the end. The solution finds both nodes efficiently using a **two-pointer** technique.

**How it works:**
1. Walk `first` to the k-th node (advance `k - 1` steps from head). `kthfirst` saves this pointer.
2. Continue walking `first` to the end while simultaneously advancing `kthend` from the head. When `first->next == nullptr`, `kthend` is exactly `k` nodes from the end.
3. Swap `kthfirst->val` and `kthend->val`.

The key insight: if `first` is at position `k` from the front and walks to the last node (position `n`), it moves `n - k` more steps. `kthend` starts at position 1 and also moves `n - k` steps, landing at position `n - k + 1 = n - (k - 1)`, which is the k-th from the end.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single pass through the list.
- **Space Complexity:** $O(1)$ — only pointer variables.

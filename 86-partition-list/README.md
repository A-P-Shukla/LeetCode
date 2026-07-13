# 86. Partition List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Two Pointers |
| Date | July 13, 2026 |
| LeetCode Link | [https://leetcode.com/problems/partition-list/](https://leetcode.com/problems/partition-list/) |

## Intuition

The solution maintains **two dummy-headed lists** — `small` for nodes with value `< x` and `large` for the rest — and merges them at the end.

**How it works:**
- Walk the original list once. Each node is appended to either the `small` or `large` list via tail pointers (`smallp`, `largep`).
- After the loop, connect the small list's tail to the head of the large list: `smallp->next = large->next`.
- Terminate the large list: `largep->next = nullptr` (prevents a cycle if the last node of the original list ended up in `small`).
- Return `small->next` (skipping the dummy head).

The relative order of nodes within each partition is preserved because nodes are appended in original traversal order.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — single pass through the list.
- **Space Complexity:** $O(1)$ — only two dummy nodes and four pointer variables; nodes are relinked, not copied.

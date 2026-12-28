# 2299. Merge Nodes in Between Zeros

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Simulation |
| Date | July 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/merge-nodes-in-between-zeros/](https://leetcode.com/problems/merge-nodes-in-between-zeros/) |

## Intuition

The list is structured as groups of non-zero nodes bookended by zeros. Each group collapses to a single node whose value is the sum of the group. We scan the list once, accumulating sums between zeros and emitting a new node for each group.

**Approach:**
- Skip the leading zero by starting at `head->next`.
- Use an `ans` pointer on a dummy head to build the result list.
- For each group: accumulate `sum` while `curr->val != 0`, then append a new node with that `sum` to the result and advance `curr` past the zero delimiter.
- When `curr` becomes `nullptr`, all groups are processed.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — every node is visited exactly once.
- **Space Complexity:** $O(g)$ — where $g$ is the number of groups; we allocate one new node per group.

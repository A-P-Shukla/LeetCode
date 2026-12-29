# 3530. Maximum Profit from Valid Topological Order in DAG

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Dynamic Programming, Bit Manipulation, Graph Theory, Topological Sort, Bitmask |
| Date | December 29, 2026 |
| LeetCode Link | [https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/) |

## Intuition

A node can be placed next only after all of its prerequisites have been placed. The solution stores prerequisite sets as bitmasks, computes their transitive closure, then uses bitmask dynamic programming to maximize the score-weighted position of each valid placement. For a state containing the placed nodes, the next position is the number of placed nodes plus one. The DP transition adds `score[node] * position` for each available node. When there are no edges, sorting scores in ascending order directly maximizes the weighted sum.

## Complexity Analysis

- **Time Complexity:** $O(n^2 + n 2^n)$ — compute prerequisite closure, then evaluate bitmask DP states and candidate placements.
- **Space Complexity:** $O(2^n + n^2)$ — store DP values and prerequisite/dependency bitmasks.

# 1866. Restore the Array From Adjacent Pairs

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table |
| Date | July 27, 2026 |
| LeetCode Link | [https://leetcode.com/problems/restore-the-array-from-adjacent-pairs/](https://leetcode.com/problems/restore-the-array-from-adjacent-pairs/) |

## Intuition

The adjacent pairs form an implicit path graph: each node is a value, each pair is an undirected edge. The original array is the unique Hamiltonian path through this graph. The two endpoints of the path are the only nodes with degree 1.

**Approach:**
- Build an adjacency list from all pairs.
- Find any node with exactly one neighbor — that is an endpoint of the original array.
- Run a DFS (or simple chain walk) from that endpoint, always moving to the unvisited neighbor (tracked by the `prev` parameter to avoid going backwards).
- The order in which nodes are visited is the restored array.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — building the adjacency list is $O(n)$; the DFS visits each node exactly once.
- **Space Complexity:** $O(n)$ — the adjacency list and the result vector each hold $O(n)$ entries.

# 1254. Number of Closed Islands

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Depth-First Search, Breadth-First Search, Union-Find, Matrix |
| Date | October 25, 2026 |
| LeetCode Link | [https://leetcode.com/problems/number-of-closed-islands/](https://leetcode.com/problems/number-of-closed-islands/) |

## Intuition

First flood-fill every land cell connected to the grid boundary. Those components are open and cannot be counted. Then scan the remaining grid; each unvisited land component is a closed island. Marking visited land as water prevents counting a component more than once.

## Complexity Analysis

- **Time Complexity:** O(m × n) — each grid cell is visited at most once.
- **Space Complexity:** O(m × n) worst case for the recursive DFS call stack.

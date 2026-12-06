# 2097. Valid Arrangement of Pairs

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Depth-First Search, Graph, Eulerian Circuit |
| Date | December 06, 2026 |
| LeetCode Link | [https://leetcode.com/problems/valid-arrangement-of-pairs/](https://leetcode.com/problems/valid-arrangement-of-pairs/) |

## Intuition

A valid arrangement requires that for every consecutive pair `(pairs[i], pairs[i+1])`, `pairs[i][1] == pairs[i+1][0]`. This is exactly an **Eulerian path** in a directed graph where each pair `[start, end]` is a directed edge from `start` to `end`.

**Hierholzer's algorithm (iterative DFS):**
1. Build an adjacency list (`graph`) mapping each `start` to a stack of its `end` values.
2. Track out-degree and in-degree for every node to find the starting node. The correct start is the node with `outDegree - inDegree == 1`; if no such node exists (the path is a circuit), any node works.
3. Run an iterative post-order DFS: push neighbors onto the call stack, and append an edge `[u, v]` to the answer *after* all edges reachable from `v` have been visited. This avoids getting stuck in dead ends before exhausting all edges.
4. Reverse the collected edges at the end — post-order DFS builds the path backwards.

**Why iterative instead of recursive:** The recursive version works but can overflow the call stack for large inputs. The iterative version replaces the implicit call stack with an explicit one (the adjacency list itself acts as the stack).

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each of the `n` edges is visited exactly once.
- **Space Complexity:** $O(n)$ — the graph, degree maps, and answer array each hold $O(n)$ entries.

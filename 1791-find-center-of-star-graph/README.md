# 1791. Find Center of Star Graph
| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Graph Theory |
| Date | 2026-12-31 |
| LeetCode Link | https://leetcode.com/problems/find-center-of-star-graph/ |

Intuition & Approach
- In a star graph the central node is incident to **every** edge. Consequently it must appear in each edge pair.
- Any two distinct edges share exactly the center node, because all other nodes have degree 1.
- Therefore the intersection of the first two edges yields the answer without scanning the rest of the list.
- Algorithm:
  1. Extract the first two edges: (a, b) and (c, d).
  2. If a equals c or d, the center is a; otherwise it is b.
- This works because the input is guaranteed to be a valid star graph and n ≥ 3, guaranteeing at least two edges.

Complexity Analysis
- **Time Complexity:** O(1). Only constant‑time operations on the first two edges are performed.
- **Space Complexity:** O(1). No additional data structures proportional to *n* are allocated.
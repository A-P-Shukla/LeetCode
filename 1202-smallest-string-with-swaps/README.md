# 1202. Smallest String With Swaps
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, String, Depth-First Search, Breadth-First Search, Union-Find, Sorting |
| Date | 2026-12-02 |
| LeetCode Link | https://leetcode.com/problems/smallest-string-with-swaps/ |

## Intuition & Approach
The swap operation is transitive: if we can swap indices *a*↔*b* and *b*↔*c*, then any character at *a*, *b*, or *c* can be moved to any of the three positions.  
Thus the index set decomposes into **connected components** under the undirected graph defined by `pairs`. Within each component the characters are completely permutable, and the lexicographically smallest arrangement is obtained by sorting the characters **ascending** and placing them back at the component’s indices sorted **ascending**.

The problem therefore reduces to:
1. Build the connectivity graph of indices.
2. Find its connected components efficiently.
3. For each component:
   - Extract its indices and the characters at those positions.
   - Sort the indices and the characters independently.
   - Write the smallest character to the smallest index, the second smallest to the second smallest, etc.

Union‑Find (Disjoint Set Union, DSU) is ideal for step 2 because it processes up to 10⁵ union operations in near‑linear time (inverse Ackermann). After all unions, a single pass over the string groups indices by their root. Sorting each component is `O(k log k)` for a component of size `k`; the total over all components is bounded by `O(N log N)` where `N = |s|`.

Why not DFS/BFS? They also give components, but they require building adjacency lists of size `O(|pairs|)` and recursive/queue overhead; DSU is simpler, uses less memory, and avoids recursion depth issues for `N = 10⁵`.

## Complexity Analysis
- **Time:**  
  - Union operations: `O(|pairs| * α(N))` (α = inverse Ackermann, ≤ 4).  
  - Grouping indices: `O(N)`.  
  - Sorting each component: total `O(N log N)` in the worst case (single component).  
  Overall: `O(N log N + |pairs|)`.
- **Space:**  
  - DSU arrays (`parent`, `size`): `O(N)`.  
  - Mapping from root to indices: `O(N)`.  
  - Additional character vectors for sorting: `O(N)`.  
  Overall: `O(N)` auxiliary space (output string reused).
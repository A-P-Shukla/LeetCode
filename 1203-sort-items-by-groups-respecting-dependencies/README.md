# 1203. Sort Items by Groups Respecting Dependencies
| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Directed Acyclic Graph |
| Date | 2026-12-03 |
| LeetCode Link | https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/ |

## Intuition & Approach
We must produce a linear ordering of **items** that respects two kinds of constraints:

1. **Item‑level dependencies** – for each `i`, every `u` in `beforeItems[i]` must appear before `i`.
2. **Group contiguity** – items belonging to the same group must occupy a consecutive block.

If we ignore the group‑contiguity requirement, the problem reduces to a classic topological sort on the item‑dependency graph.  
If we ignore item‑level dependencies, the problem reduces to ordering groups arbitrarily (any permutation works).  

The key observation is that **group contiguity can be enforced by topologically sorting the groups themselves**.  
A dependency `u → i` falls into three cases:

* **Same group** (`group[u] == group[i]`): contributes only to the item graph.
* **Different groups** (`group[u] != group[i]`): forces **group[u]** to appear before **group[i]** in the final ordering, in addition to the item‑level edge.

Thus we can construct **two DAGs**:

* **Item graph** – vertices are items, edges are all `u → i`.
* **Group graph** – vertices are groups (including newly created groups for items with `group[i] == -1`), edges are derived from cross‑group item dependencies.

Both graphs must be acyclic; otherwise no valid ordering exists.

Algorithm steps:

1. **Normalize groups**  
   Items with `group[i] == -1` are each assigned a **unique new group id** (`m, m+1, …`). This guarantees every item belongs to exactly one group, simplifying later steps.

2. **Build adjacency lists and indegree counters** for both graphs while scanning `beforeItems`.  
   - For each edge `u → i`:
     * Add to `itemAdj[u]` and increment `itemIndeg[i]`.
     * If `group[u] != group[i]`, add edge `group[u] → group[i]` to `groupAdj` and increment `groupIndeg[group[i]]`.

3. **Topological sort the items** (Kahn’s algorithm).  
   If the sorted list does **not contain all `n` items**, a cycle exists → return empty.

4. **Topological sort the groups** (same algorithm).  
   If the sorted list does **not contain all distinct groups**, a cycle exists → return empty.

5. **Collect items per group** in the order produced by the item topological sort.  
   Create a map `groupId → vector<item>` preserving intra‑group ordering.

6. **Compose the final answer** by iterating the groups in their topological order and concatenating the stored item vectors.

The algorithm respects all constraints: item dependencies are guaranteed by the item sort; group ordering guarantees that all cross‑group dependencies are satisfied; and items of a group appear consecutively because we emit the whole group block at once.

## Complexity Analysis
*Let* `n` be the number of items, `m'` the total number of groups after normalization (`m' ≤ n + m`).  
*Let* `E` be the total number of dependency edges (`∑ |beforeItems[i]|`).

* **Time Complexity** – `O(n + E + m')`  
  * Building graphs: `O(n + E)`  
  * Two Kahn traversals: each `O(V + E)` where `V` is `n` for items and `m'` for groups.  
  * Final assembly: `O(n)`.

* **Space Complexity** – `O(n + E + m')`  
  * Adjacency lists for items and groups, indegree arrays, and auxiliary vectors.

Both bounds satisfy the problem limits (`n ≤ 3·10⁴`).
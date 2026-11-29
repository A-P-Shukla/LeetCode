# 2076. Process Restricted Friend Requests
| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Union-Find, Graph Theory |
| Date | 2026-11-29 |
| LeetCode Link | https://leetcode.com/problems/process-restricted-friend-requests/ |

## Intuition & Approach
The network evolves by repeatedly merging two people’s friendship groups.  
A *restriction* `[x, y]` forbids the two groups that contain `x` and `y` from ever becoming the same component, either directly or indirectly.

The natural data structure for maintaining disjoint sets under merge operations is **Union‑Find (Disjoint Set Union)** with path compression and union by rank.  

For each incoming request `(u, v)` we:

1. Find the current representatives `ru = find(u)` and `rv = find(v)`.
2. If `ru == rv` the two persons are already in the same component → request succeeds.
3. Otherwise, simulate the merge and verify that no restriction would become violated:
   - For every restriction `[x, y]`, obtain `rx = find(x)` and `ry = find(y)`.
   - If `{rx, ry}` equals `{ru, rv}` then merging `ru` and `rv` would connect `x` and `y`, violating the restriction → request fails.
4. If no restriction is violated, perform `union(ru, rv)` and mark the request as successful.

With `n ≤ 1000`, `|restrictions| ≤ 1000`, and `|requests| ≤ 1000`, a straightforward O(|requests|·|restrictions|·α(n)) scan is well within limits (≈10⁶ operations). More sophisticated structures (e.g., tracking restrictions per component) are unnecessary and would add complexity without measurable benefit.

## Complexity Analysis
- **Time Complexity:**  
  For each request we scan all restrictions: `O(R * Q * α(n))`, where `R = restrictions.size()`, `Q = requests.size()`, and `α` is the inverse Ackermann function (practically constant). With the given limits this becomes at most ~10⁶ operations.

- **Space Complexity:**  
  `O(n + R)` for the Union‑Find arrays and the stored restrictions list.
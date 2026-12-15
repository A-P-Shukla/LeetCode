# 1992. Find All Groups of Farmland
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Depth-First Search, Breadth-First Search, Matrix |
| Date | 2026-12-15 |
| LeetCode Link | https://leetcode.com/problems/find-all-groups-of-farmland/ |

## Intuition & Approach
The farmland groups are guaranteed to be **axis‑aligned rectangles** and no two groups touch each other orthogonally.  
This property allows a *single‑pass* scan of the matrix:

1. Iterate row‑major order.  
2. When a cell `(r, c)` contains `1`, it must be the **top‑left corner** of a new rectangle because any cell above or to the left would have been visited earlier (and would have turned the current cell to `0`).  
3. Expand rightwards from `(r, c)` until the first `0` to obtain the rectangle’s **right boundary** `c2`.  
4. Expand downwards from `(r, c)` until the first `0` to obtain the **bottom boundary** `r2`.  
5. All cells inside `[r..r2][c..c2]` belong to this group; set them to `0` (or mark visited) to prevent re‑processing.  
6. Record `[r, c, r2, c2]`.

Why not BFS/DFS?  
A generic flood‑fill would also work but incurs extra overhead (queue, recursion) while visiting each cell repeatedly during neighbor checks. Because rectangles are solid and isolated, direct boundary expansion yields linear time with a simpler implementation.

## Complexity Analysis
- **Time Complexity:** Each cell is examined a constant number of times: once during the outer scan and at most once while zeroing its rectangle. Hence `O(m·n)`.
- **Space Complexity:** In‑place modification uses `O(1)` extra space besides the output list. (If the input must stay unchanged, an auxiliary `bool visited[m][n]` would add `O(m·n)`.)
# 2088. Count Fertile Pyramids in a Land
| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Dynamic Programming, Matrix |
| Date | 2026-12-14 |
| LeetCode Link | https://leetcode.com/problems/count-fertile-pyramids-in-a-land/ |

## Intuition & Approach
The definition of a (regular) pyramid requires that, starting from an apex cell, each subsequent row expands uniformly one cell to the left and right.  
Consequently, the height that can be achieved from a given apex is limited by the *smallest* possible height among the three cells directly below it (left‑down, down, right‑down).  
If any of those three cells cannot support a pyramid of height `h‑1`, the current apex cannot support height `h`.  
This observation yields a classic DP recurrence identical to the one used for “largest 1‑bordered square”, but now with three children instead of four.

The same reasoning applies upside‑down for inverse pyramids: an apex at the bottom depends on the three cells directly above it.

A naïve enumeration of every apex and every possible height would be O(m·n·min(m,n)) – far too slow for 10⁵ cells.  
The DP recurrence collapses the inner loop, giving O(m·n) total work.

**Steps**

1. **Downward DP (`down[i][j]`)** – maximum pyramid height with apex at `(i,j)` opening downwards.  
   *If `grid[i][j]==0` → 0.*  
   *Else* `down[i][j] = 1 + min(down[i+1][j-1], down[i+1][j], down[i+1][j+1])`.  
   Iterate rows from bottom to top, columns left‑to‑right, guarding borders (out‑of‑bounds treated as 0).

2. **Upward DP (`up[i][j]`)** – maximum inverse pyramid height with apex at `(i,j)` opening upwards.  
   Same recurrence but referencing row `i‑1`. Iterate rows from top to bottom.

3. **Counting** – a pyramid of height `h` contributes `(h‑1)` valid plots (heights 2…h). Hence add `max(down[i][j]‑1,0)` for each cell, and similarly for `up`.

4. **Return** the sum of both contributions.

The algorithm uses only two auxiliary `m×n` integer matrices and runs in linear time.

## Complexity Analysis
- **Time Complexity:** `O(m·n)` – each DP pass visits every cell once, constant work per cell.
- **Space Complexity:** `O(m·n)` – two extra matrices of size `m·n`. The call stack depth is `O(1)`.
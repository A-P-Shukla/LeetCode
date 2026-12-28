# 2428. Equal Row and Column Pairs

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Matrix, Simulation |
| Date | July 24, 2026 |
| LeetCode Link | [https://leetcode.com/problems/equal-row-and-column-pairs/](https://leetcode.com/problems/equal-row-and-column-pairs/) |

## Intuition

We need to count pairs `(r, c)` where row `r` and column `c` of the grid are identical sequences. A map from sequence to count lets us look up each column in constant time after indexing all rows.

**Approach:**
- Insert every row vector into a frequency map `mp`.
- For each column `c`, build its vector by reading `grid[0][c], grid[1][c], ..., grid[n-1][c]`.
- Look up that vector in `mp` and add its frequency to the answer.

The final count is the total number of matching row–column pairs.

## Complexity Analysis

- **Time Complexity:** $O(n^2)$ — building the row map takes $O(n^2)$ (each row has $n$ elements); building and looking up each of the $n$ column vectors also takes $O(n^2)$ total.
- **Space Complexity:** $O(n^2)$ — the map stores up to $n$ row vectors of length $n$.

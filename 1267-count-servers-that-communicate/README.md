# 1267. Count Servers that Communicate

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Depth-First Search, Union Find, Matrix, Counting |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-servers-that-communicate/](https://leetcode.com/problems/count-servers-that-communicate/) |

## Intuition

Two servers can communicate if they share the same row or column. A server is "isolated" (cannot communicate) only if it is the sole server in both its row and its column. We want to count all servers that are *not* isolated.

**Two-pass counting approach:**
- **Pass 1:** Count the number of servers in each row (`rowCount[i]`) and each column (`colCount[j]`).
- **Pass 2:** For each server at position `(i, j)`, include it in the answer if `rowCount[i] > 1` (another server shares its row) **or** `colCount[j] > 1` (another server shares its column).

**Why two separate passes:** We need the complete row and column totals before we can classify any individual server. A single pass cannot determine whether a server is isolated because we haven't yet seen what comes after it in the same row/column.

**Why not DFS or Union-Find:** Those approaches correctly solve the problem but are heavier than needed. The key insight is that communication is determined purely by row/column membership, not by graph connectivity — so linear counting is sufficient and faster.

## Complexity Analysis

- **Time Complexity:** $O(m \times n)$ — two full passes over the grid.
- **Space Complexity:** $O(m + n)$ — one count array per row and one per column.

# 178. Rank Scores

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Database |
| Date | September 18, 2026 |
| LeetCode Link | [https://leetcode.com/problems/rank-scores/](https://leetcode.com/problems/rank-scores/) |

## Intuition

The problem asks for a **dense rank** of scores: scores with the same value share the same rank, and the next rank immediately follows (no gaps). MySQL's `DENSE_RANK()` window function does exactly this.

**Query structure:**
- `DENSE_RANK() OVER (ORDER BY score DESC)` assigns rank 1 to the highest score, rank 2 to the next distinct score, and so on — no gaps when scores tie.
- The outer `ORDER BY score DESC` ensures the result is returned in descending score order as required.

The backtick-quoted alias `` `rank` `` is necessary because `rank` is a reserved keyword in MySQL.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — sorting dominates for most database engines.
- **Space Complexity:** $O(n)$ — the window function materializes the sorted set.

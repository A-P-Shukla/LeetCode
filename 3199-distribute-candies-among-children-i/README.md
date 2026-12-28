# 3199. Distribute Candies Among Children I

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Math, Combinatorics, Enumeration |
| Date | July 27, 2026 |
| LeetCode Link | [https://leetcode.com/problems/distribute-candies-among-children-i/](https://leetcode.com/problems/distribute-candies-among-children-i/) |

## Intuition

We have three children and must give them non-negative integers that sum to `n`, each no more than `limit`. With `n` and `limit` both small (≤ 50), exhaustive enumeration over all valid assignments is fast enough.

**Approach:**
- Enumerate all pairs `(i, j)` where `i` is the candy count for child 1 and `j` for child 2, both in `[0, limit]`.
- For each pair, the third child gets `k = n - i - j`. Check if `k` is in `[0, limit]`. If so, increment the count.

The two nested loops run at most `(limit + 1)²` iterations, which is at most 2601 for the given constraints.

## Complexity Analysis

- **Time Complexity:** $O(\text{limit}^2)$ — two nested loops each of length `limit + 1`.
- **Space Complexity:** $O(1)$ — only a counter and loop variables are used.

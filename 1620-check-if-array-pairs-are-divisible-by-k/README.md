# 1620. Check If Array Pairs Are Divisible by k

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Counting |
| Date | August 25, 2026 |
| LeetCode Link | [https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/](https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/) |

## Intuition

Two numbers sum to a multiple of `k` when their remainders modulo `k` add up to `k` (or both are 0). So the problem reduces to checking that remainders can be matched as complementary pairs.

**Approach:**
- Compute each element's remainder as `((arr[i] % k) + k) % k` to handle negative values correctly.
- Build a frequency map of remainders.
- Remainder 0 must appear an even number of times (elements pair with each other).
- For every other remainder `r` from 1 to `k-1`, its frequency must equal the frequency of `k - r`.

If any condition fails, return `false`; otherwise return `true`.

## Complexity Analysis

- **Time Complexity:** $O(n + k)$ — one pass to build the frequency map, one pass over remainders 1 to `k-1`.
- **Space Complexity:** $O(k)$ — the frequency map has at most `k` distinct remainder values.

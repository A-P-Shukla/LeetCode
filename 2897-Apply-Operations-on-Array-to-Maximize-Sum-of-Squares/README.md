# 2897. Apply Operations on Array to Maximize Sum of Squares

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Hash Table, Greedy, Bit Manipulation |
| Date | October 12, 2026 |
| LeetCode Link | [https://leetcode.com/problems/apply-operations-on-array-to-maximize-sum-of-squares/](https://leetcode.com/problems/apply-operations-on-array-to-maximize-sum-of-squares/) |

## Intuition

AND/OR redistributes set bits without changing each bits total count. Assign each available bit to the earliest possible output number, producing the largest values first. Sum the first k constructed values squared modulo 1,000,000,007.

## Complexity Analysis

- **Time Complexity:** O(30n + k) — assign up to 30 bit positions across n values, then sum k squares.
- **Space Complexity:** O(n) for constructed values, plus O(30) bit counters.

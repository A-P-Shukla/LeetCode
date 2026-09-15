# 932. Monotonic Array

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array |
| Date | September 15, 2026 |
| LeetCode Link | [https://leetcode.com/problems/monotonic-array/](https://leetcode.com/problems/monotonic-array/) |

## Intuition

The solution counts how many consecutive pairs satisfy the non-decreasing condition (`counti`) and the non-increasing condition (`countd`) separately. If either count equals `n - 1` (the total number of adjacent pairs), every pair satisfies that condition and the array is monotonic in the corresponding direction.

This avoids needing to determine direction first and handles the edge case of a constant array (which is both non-decreasing and non-increasing) correctly, since a constant array will satisfy both conditions fully.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — two independent linear passes.
- **Space Complexity:** $O(1)$ — only two counters.

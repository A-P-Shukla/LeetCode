# 3727. Maximum Alternating Sum of Squares

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Greedy, Sorting |
| Date | October 13, 2026 |
| LeetCode Link | [https://leetcode.com/problems/maximum-alternating-sum-of-squares/](https://leetcode.com/problems/maximum-alternating-sum-of-squares/) |

## Intuition

Square each value, then sort the squares. Maximize the alternating score by assigning the largest half to positive positions and the smallest half to negative positions. Summing sorted values with negative signs on the first floor(n/2) entries gives the optimum.

## Complexity Analysis

- **Time Complexity:** O(n log n) — sorting dominates.
- **Space Complexity:** O(1) auxiliary space when sorting in place.

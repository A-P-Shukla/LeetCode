# 1385. Find the Distance Value Between Two Arrays

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Two Pointers, Binary Search, Sorting |
| Date | November 5, 2026 |
| LeetCode Link | [https://leetcode.com/problems/find-the-distance-value-between-two-arrays/](https://leetcode.com/problems/find-the-distance-value-between-two-arrays/) |

## Intuition

Sort arr2, then use lower_bound for each value in arr1. The closest possible values in sorted arr2 are the lower-bound element and its predecessor. Count the value only when both are farther than d.

## Complexity Analysis

- **Time Complexity:** O(m log m + n log m) — sort arr2 and binary-search once per arr1 value.
- **Space Complexity:** O(log m) auxiliary space for sorting, depending on implementation.

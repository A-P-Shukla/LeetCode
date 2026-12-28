# 2113. Find the Kth Largest Integer in the Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, String, Divide and Conquer, Sorting, Heap (Priority Queue) |
| Date | August 01, 2026 |
| LeetCode Link | [https://leetcode.com/problems/find-the-kth-largest-integer-in-the-array/](https://leetcode.com/problems/find-the-kth-largest-integer-in-the-array/) |

## Intuition

The numbers are given as strings and can be very large (up to 10000 digits), so direct integer conversion would overflow. String comparison can substitute for numeric comparison if we handle differing lengths correctly.

**Approach:**
- Sort the string array with a custom comparator: shorter strings are numerically smaller; for equal-length strings, lexicographic order matches numeric order.
- After sorting in ascending order, the `k`-th largest is at index `nums.size() - k`.

This avoids any big-integer library while still producing the correct numeric ordering.

## Complexity Analysis

- **Time Complexity:** $O(n \cdot L \log n)$ — sorting `n` strings each of length up to $L$ uses $O(n \log n)$ comparisons, each costing $O(L)$.
- **Space Complexity:** $O(1)$ extra — sorting is in place.

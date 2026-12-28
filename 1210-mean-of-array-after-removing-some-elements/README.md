# 1210. Mean of Array After Removing Some Elements

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Sorting |
| Date | July 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/mean-of-array-after-removing-some-elements/](https://leetcode.com/problems/mean-of-array-after-removing-some-elements/) |

## Intuition

The problem asks for the mean after removing the bottom 5 % and top 5 % of elements. Because the array size `n` is always a multiple of 20, exactly `n/20` elements must be dropped from each end.

**Approach:**
- Sort the array so the smallest elements are at the front and the largest at the back.
- Sum the middle portion from index `n/20` up to (but not including) index `n - n/20`.
- Divide by the count of remaining elements `n - 2 * (n/20)` to get the mean.

Sorting makes the boundary indices exact, and the rest is a single linear scan.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — dominated by sorting.
- **Space Complexity:** $O(1)$ extra — the sort is in place and only a running sum is kept.

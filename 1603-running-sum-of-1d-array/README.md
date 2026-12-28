# 1603. Running Sum of 1d Array

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Prefix Sum |
| Date | July 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/running-sum-of-1d-array/](https://leetcode.com/problems/running-sum-of-1d-array/) |

## Intuition

A running sum at index `i` is just the sum of all elements from index 0 through `i`. Each element depends only on the previous running sum, so we can compute it in a single left-to-right pass without any extra storage.

**Approach:**
- Modify `nums` in place. Starting from index 1, set `nums[i] += nums[i-1]`.
- After the loop, `nums[i]` holds the sum of the original `nums[0..i]`.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass over the array.
- **Space Complexity:** $O(1)$ extra — the transformation is done in place.

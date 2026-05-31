# 162. Find Peak Element

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Binary Search |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/find-peak-element/](https://leetcode.com/problems/find-peak-element/) |

## Intuition

The problem guarantees `nums[-1] = nums[n] = -∞` (virtual boundaries), so a peak always exists. The $O(\log n)$ requirement points to **Binary Search**.

**Why binary search works here (non-obvious):**
At any midpoint `mid`, comparing `nums[mid]` with `nums[mid+1]` tells us which side of the array must contain a peak:

- If `nums[mid] > nums[mid+1]`: we are on a descending slope. Either `mid` itself is a peak, or there is a higher point to its left. Either way, the left half `[low, mid]` contains a peak.
- If `nums[mid] < nums[mid+1]`: we are on an ascending slope. The right half `[mid+1, high]` must contain a peak (it can't keep ascending forever since `nums[n] = -∞`).

This halves the search space at each step, even though the array is not globally sorted. The invariant is: **the current search range always contains at least one peak**.

**Contrast with 852 (Peak Index in Mountain Array):** That problem guarantees exactly one peak in a strict mountain shape. This problem may have multiple peaks and only requires finding any one of them.

## Complexity Analysis

- **Time Complexity:** $O(\log n)$ — the search space halves at each step.
- **Space Complexity:** $O(1)$.

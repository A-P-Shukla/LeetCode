# 852. Peak Index in a Mountain Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Binary Search |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/peak-index-in-a-mountain-array/](https://leetcode.com/problems/peak-index-in-a-mountain-array/) |

## Intuition

A mountain array is strictly increasing up to a peak, then strictly decreasing. A linear scan is $O(n)$; the problem guarantees a unique peak, which means **binary search** can find it in $O(\log n)$.

**Binary search on the slope:**
At any `mid`, comparing `arr[mid]` with `arr[mid+1]` reveals which side of the peak we are on:
- `arr[mid] < arr[mid+1]`: we are on the **ascending** slope — the peak is strictly to the right. Set `low = mid + 1`.
- `arr[mid] > arr[mid+1]`: we are on the **descending** slope, or `mid` is the peak — the peak is at `mid` or to the left. Set `high = mid`.

The loop terminates when `low == high`, at which point both converge on the peak index.

**Why this is safe (no out-of-bounds):** `mid` is always less than `arr.size() - 1` when `low < high`, so `arr[mid+1]` is always a valid access.

**Why the invariant holds:** At every step, the range `[low, high]` is guaranteed to contain the peak. The ascending/descending comparison eliminates the half that cannot contain it. Since the mountain shape guarantees a peak exists, the range never shrinks to an empty interval incorrectly.

**Contrast with 162 (Find Peak Element):** Problem 162 allows multiple peaks and the array has no guaranteed mountain shape — the proof of correctness is less obvious there. Here the strict mountain structure makes the binary search intuition more direct.

## Complexity Analysis

- **Time Complexity:** $O(\log n)$ — the search space halves at each step.
- **Space Complexity:** $O(1)$ — only two pointers.

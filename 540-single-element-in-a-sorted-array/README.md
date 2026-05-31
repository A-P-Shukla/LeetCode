# 540. Single Element in a Sorted Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Binary Search |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/single-element-in-a-sorted-array/](https://leetcode.com/problems/single-element-in-a-sorted-array/) |

## Intuition

The array has pairs of identical elements with one element appearing exactly once. The $O(\log n)$ requirement points to **binary search**.

**Parity-based binary search:**
Before the single element, each pair occupies positions `(even, odd)` — e.g., a pair at indices `(0,1)`, `(2,3)`, etc. After the single element shifts things, pairs occupy `(odd, even)` positions. We use this parity flip to decide which half to search.

**Algorithm:**
- Always snap `mid` to an even index: `if (mid % 2 == 1) mid--`.
- Check if `nums[mid] == nums[mid+1]`:
  - **Yes:** the pair at `mid` is intact — the single element is somewhere to the **right**. Set `low = mid + 2`.
  - **No:** the pair is broken — the single element is at `mid` or to the **left**. Set `high = mid`.
- When `low == high`, we've converged on the single element.

**Why snap to even:** The invariant "pair starts at an even index" only holds *before* the single element. Snapping to even ensures we are always checking a "pair start" position, making the `nums[mid] == nums[mid+1]` comparison meaningful.

**Why this always terminates correctly:** The search space shrinks by at least 2 at each step, and `nums[low]` is maintained as a valid answer. When `low == high`, it must be the single element.

## Complexity Analysis

- **Time Complexity:** $O(\log n)$ — the search space halves at each step.
- **Space Complexity:** $O(1)$ — only two pointers.

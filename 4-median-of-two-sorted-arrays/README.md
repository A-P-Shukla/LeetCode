# 4. Median of Two Sorted Arrays

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Binary Search, Divide and Conquer |
| Date | July 29, 2026 |
| LeetCode Link | [https://leetcode.com/problems/median-of-two-sorted-arrays/](https://leetcode.com/problems/median-of-two-sorted-arrays/) |

## Intuition

The solution uses **binary search on the smaller array** to find the correct partition point in $O(\log(\min(m, n)))$ time, far better than the naive $O(m + n)$ merge approach.

**Core idea:** Imagine partitioning both arrays so that all elements on the left of the combined cut are ≤ all elements on the right. If the combined left half has size $\lfloor (m+n+1)/2 \rfloor$, the median can be read directly from the boundary elements.

**Binary search mechanics:**
- `cut1` is the number of elements taken from `nums1` for the left partition; `cut2 = (n1+n2+1)/2 - cut1` is the complementary count from `nums2`.
- Boundary sentinel values (`INT_MIN` / `INT_MAX`) handle the cases where a partition falls at the very start or end of an array.
- The partition is valid when `l1 <= r2 && l2 <= r1`. If `l1 > r2`, move the partition left in `nums1` (`high = cut1 - 1`); otherwise move it right.
- For an even total length, the median is the average of `max(l1, l2)` and `min(r1, r2)`. For odd, it is `max(l1, l2)`.

The function swaps arrays so binary search always runs on the shorter one.

## Complexity Analysis

- **Time Complexity:** $O(\log(\min(m, n)))$ — binary search on the smaller array.
- **Space Complexity:** $O(1)$ — only a fixed number of pointer variables.

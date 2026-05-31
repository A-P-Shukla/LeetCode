# 88. Merge Sorted Array

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Two Pointers, Sorting |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/merge-sorted-array/](https://leetcode.com/problems/merge-sorted-array/) |

## Intuition

`nums1` has enough space at the end (the last `n` slots are zeros) to hold the merged result. Merging from the front would require shifting elements rightward — expensive and error-prone. Instead, we fill from the **back**.

**Three-pointer approach (fill from the end):**
- `p1 = m - 1` — last real element of `nums1`
- `p2 = n - 1` — last element of `nums2`
- `p = m + n - 1` — write position (last slot of `nums1`)

At each step, we compare `nums1[p1]` and `nums2[p2]`, write the larger to `nums1[p]`, and advance the corresponding pointer and `p` leftward.

**Why this is safe:** We only write to positions `≥ m`, which are the empty slots. The write pointer `p` always stays ahead of (or equal to) `p1`, so we never overwrite an unprocessed element of `nums1`.

**Remaining elements:** If `p2 >= 0` after the main loop, the remaining `nums2` elements are smaller than everything already placed — copy them directly. If `p1 >= 0`, those elements are already in their correct positions in `nums1` — no action needed.

## Complexity Analysis

- **Time Complexity:** $O(m + n)$ — each element from both arrays is placed exactly once.
- **Space Complexity:** $O(1)$ — in-place merge with no auxiliary array.

# 283. Move Zeroes

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Two Pointers |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/move-zeroes/](https://leetcode.com/problems/move-zeroes/) |

## Intuition

We need to move all zeros to the end while preserving the relative order of non-zero elements, in-place. The **slow-pointer compaction** approach handles this cleanly.

**Algorithm — two phases:**
- `insertPos` starts at 0 and marks the next slot for a non-zero value.
- **Phase 1:** Scan left to right. Whenever a non-zero element is found, write it to `nums[insertPos]` and advance `insertPos`. This compacts all non-zero elements to the front in their original order.
- **Phase 2:** Fill `nums[insertPos]` through `nums[n-1]` with zeros.

**Why two phases instead of swapping:** A swap-based approach (like the two-pointer variant used in Move Zeroes discussions) also works but may unnecessarily write zeros early only to overwrite them later. The two-phase write is simpler to reason about and avoids redundant work.

**Why relative order is preserved:** We scan left to right and write non-zeros in the order we encounter them — so their relative positions are unchanged.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — Phase 1 scans the full array once; Phase 2 fills at most $n$ zeros.
- **Space Complexity:** $O(1)$ — in-place modification with only a single pointer variable.

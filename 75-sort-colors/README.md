# 75. Sort Colors

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Two Pointers, Sorting |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/sort-colors/](https://leetcode.com/problems/sort-colors/) |

## Intuition

The problem is a classic application of the **Dutch National Flag algorithm** (Dijkstra, 1976). A two-pass counting sort works but requires two passes. The DNF algorithm sorts in a **single pass** using three pointers that maintain the following invariant at all times:

- `nums[0..low-1]` — all 0s
- `nums[low..mid-1]` — all 1s
- `nums[mid..high]` — unexamined
- `nums[high+1..n-1]` — all 2s

**Transitions:**
- `nums[mid] == 0`: swap with `nums[low]`, advance both `low` and `mid` (the swapped element is known to be 1, already examined).
- `nums[mid] == 1`: advance `mid` only.
- `nums[mid] == 2`: swap with `nums[high]`, decrement `high` only — **do not advance `mid`** because the swapped element from `high` is unexamined and must be processed.

The loop terminates when `mid > high`, meaning the unexamined region is empty.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each element is examined at most once; `mid` only advances and `high` only decreases.
- **Space Complexity:** $O(1)$ — in-place with only three pointer variables.

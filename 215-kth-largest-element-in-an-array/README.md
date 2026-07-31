# 215. Kth Largest Element in an Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Divide and Conquer, Sorting, Heap (Priority Queue), Quickselect |
| Date | July 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/kth-largest-element-in-an-array/](https://leetcode.com/problems/kth-largest-element-in-an-array/) |

## Intuition

The solution uses a **min-heap of size `nums.size()`** (all elements). After inserting every element, it pops `nums.size() - k + 1` elements, leaving the k-th largest at the top.

**How it works:**
- A `priority_queue` with `greater<int>` comparator is a min-heap: the smallest element is always at the top.
- Push all elements. Pop `nums.size() - k` elements (the smallest ones). The top is then the k-th largest.

**Note:** The loop counter runs from `i = 0` to `nums.size() - k` (inclusive), so it pops exactly `nums.size() - k + 1` elements, returning the last popped value. This is equivalent to popping until `k - 1` elements remain and then reading the top.

An alternative $O(n)$ approach (Quickselect) exists, but this heap approach is straightforward and $O(n \log n)$.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — inserting $n$ elements and popping $n - k + 1$.
- **Space Complexity:** $O(n)$ — the heap holds all elements.

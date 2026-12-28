# 2316. Count Hills and Valleys in an Array

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array |
| Date | September 15, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-hills-and-valleys-in-an-array/](https://leetcode.com/problems/count-hills-and-valleys-in-an-array/) |

## Intuition

Consecutive duplicate values in the array form a "plateau" that counts as a single element for the purpose of identifying hills and valleys. Deduplicating first simplifies the check to a straightforward neighbor comparison.

**Approach:**
- Build a deduplicated array `a` by keeping only elements that differ from the previous one.
- Scan `a` from index 1 to `a.size() - 2`. A position `i` is a hill if `a[i] > a[i-1]` and `a[i] > a[i+1]`; it is a valley if `a[i] < a[i-1]` and `a[i] < a[i+1]`. Increment the counter for each such position.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass to deduplicate and one pass to count.
- **Space Complexity:** $O(n)$ — the deduplicated array `a` can be at most size $n$.

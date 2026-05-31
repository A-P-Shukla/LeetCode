# 349. Intersection of Two Arrays

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Hash Table, Two Pointers, Binary Search, Sorting |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/intersection-of-two-arrays/](https://leetcode.com/problems/intersection-of-two-arrays/) |

## Intuition

The result contains each unique common element exactly once. The **hash set** approach handles both the lookup and deduplication in one structure.

**Two-set approach:**
1. Insert all elements of `nums1` into `set1` — $O(m)$ time and space.
2. Scan `nums2`. For each element, if it exists in `set1`, insert it into a `result` set.
3. Convert `result` to a vector.

Using a set for the result automatically deduplicates: if `nums2` contains the same value multiple times and it exists in `set1`, it is only added once.

**Why not a sorted two-pointer approach:** Sorting both arrays then merging with two pointers also works in $O(m \log m + n \log n)$ time and $O(1)$ extra space (excluding output). The hash set approach is $O(m + n)$ time at the cost of $O(m)$ space — preferable when the arrays are large and unsorted.

**Python one-liner:** `set(nums1) & set(nums2)` converts both arrays to sets and computes the intersection with the `&` operator — identical logic, more concise.

## Complexity Analysis

- **Time Complexity:** $O(m + n)$ — $O(m)$ to build `set1`, $O(n)$ to scan `nums2`.
- **Space Complexity:** $O(m)$ — the hash set for `nums1`; the result set is at most $O(\min(m, n))$.

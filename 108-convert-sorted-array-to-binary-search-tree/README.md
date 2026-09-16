# 108. Convert Sorted Array to Binary Search Tree

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Divide and Conquer, Tree, Binary Search Tree, Binary Tree |
| Date | September 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) |

## Intuition

A **height-balanced BST** requires the depths of the two subtrees to differ by at most one. Picking the **middle element** of a sorted array as the root guarantees this: the left and right subarrays that become subtrees are of equal (or off-by-one) size.

`solve(l, h, nums)` recursively:
1. Base case: `l > h` → return `null`.
2. Pick `mid = l + (h - l) / 2` as the root value.
3. Recurse left on `[l, mid-1]` and right on `[mid+1, h]`.

The midpoint formula `l + (h - l) / 2` avoids integer overflow for large index values.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — every element is visited once to create a node.
- **Space Complexity:** $O(\log n)$ — recursion depth equals the tree height, which is $\lfloor \log_2 n \rfloor + 1$.

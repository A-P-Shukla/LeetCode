# 1569. Number of Ways to Reorder Array to Get Same BST

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Math, Divide and Conquer, Dynamic Programming, Tree, Union-Find, Binary Search Tree, Memoization, Combinatorics, Binary Tree |
| Date | October 18, 2026 |
| LeetCode Link | [https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/](https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/) |

## Intuition

The first value is the BST root. Split remaining values into left and right subtree sequences, preserving relative order. Recursively count each side, then multiply by the binomial coefficient for interleaving both sides. Pascal triangle supplies coefficients modulo 1,000,000,007. Subtract one to exclude the original ordering.

## Complexity Analysis

- **Time Complexity:** O(n²) — build Pascal triangle in O(n²); recursive partitions do O(n²) element work in the worst case.
- **Space Complexity:** O(n²) for Pascal triangle, plus recursive sequences and call stack.

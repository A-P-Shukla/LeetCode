# 975. Range Sum of BST

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Tree, Depth-First Search, Binary Search Tree, Binary Tree |
| Date | July 23, 2026 |
| LeetCode Link | [https://leetcode.com/problems/range-sum-of-bst/](https://leetcode.com/problems/range-sum-of-bst/) |

## Intuition

The solution performs an **in-order traversal** (left, root, right) and accumulates the sum of all values in the range `[low, high]`. When a node's value falls within the range, it is added to `sum`.

A more BST-aware optimization would skip the left subtree when `root->val <= low` and the right subtree when `root->val >= high`, reducing unnecessary traversal. The current solution visits all nodes regardless, but is correct.

The `sum` is passed by reference so the recursive helper can update it directly without returning values.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — all nodes are visited in this implementation.
- **Space Complexity:** $O(h)$ — recursion stack depth where $h$ is the tree height.

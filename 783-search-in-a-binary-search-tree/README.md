# 783. Search in a Binary Search Tree

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Tree, Binary Search Tree, Binary Tree |
| Date | July 23, 2026 |
| LeetCode Link | [https://leetcode.com/problems/search-in-a-binary-search-tree/](https://leetcode.com/problems/search-in-a-binary-search-tree/) |

## Intuition

The solution finds the node with the target value using an **in-order traversal** combined with an equality check. When the traversal visits a node whose `val` matches `k`, it sets the output pointer `ans`.

A more efficient approach would exploit the BST property (go left if `val > k`, right if `val < k`) for $O(h)$ time instead of $O(n)$. The in-order traversal visits every node, giving $O(n)$ regardless of the tree structure — but it is correct and straightforward.

The reference parameter `ans` is passed by pointer reference (`TreeNode*&`) so it can be updated inside the recursive helper without returning from every frame.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — full in-order traversal.
- **Space Complexity:** $O(h)$ — recursion stack depth where $h$ is the tree height; worst case $O(n)$ for a skewed tree.

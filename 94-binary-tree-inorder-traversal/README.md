# 94. Binary Tree Inorder Traversal

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Stack, Tree, Depth-First Search, Binary Tree |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/binary-tree-inorder-traversal/](https://leetcode.com/problems/binary-tree-inorder-traversal/) |

## Intuition

**Inorder traversal** visits nodes in **left → root → right** order. For a Binary Search Tree, this produces values in non-decreasing sorted order — a useful property exploited in many BST problems (e.g., 98, 501).

**Recursive approach:**
The definition maps directly to code:
1. Recurse into the left subtree.
2. Record the current node's value.
3. Recurse into the right subtree.

The base case is a null node, which returns immediately.

**Iterative alternative (not implemented here but worth knowing):** Use an explicit stack. Push nodes while going left; when you can't go further left, pop, record, then move right. This avoids recursion stack overflow for very deep trees and is $O(n)$ time, $O(h)$ space — identical to the recursive version.

**Why inorder matters:** For a valid BST, inorder traversal produces a strictly increasing sequence. This is the basis for BST validation (problem 98) and finding modes (problem 501).

## Complexity Analysis

- **Time Complexity:** $O(n)$ — every node is visited exactly once.
- **Space Complexity:** $O(h)$ — the implicit recursion stack depth equals the tree height $h$. Worst case $O(n)$ for a skewed tree; $O(\log n)$ for a balanced tree.

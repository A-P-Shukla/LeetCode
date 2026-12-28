# 1427. All Elements in Two Binary Search Trees

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Tree, Depth-First Search, Binary Search Tree, Sorting, Binary Tree |
| Date | August 05, 2026 |
| LeetCode Link | [https://leetcode.com/problems/all-elements-in-two-binary-search-trees/](https://leetcode.com/problems/all-elements-in-two-binary-search-trees/) |

## Intuition

An in-order traversal of a BST yields its elements in sorted order. If we run simultaneous in-order traversals of both trees and merge them like the merge step of merge sort, we get the combined sorted list without ever materializing the full traversals first.

**Approach:**
- Use two explicit stacks `s1` and `s2` to simulate the in-order traversal of each tree iteratively.
- At each step, push left children onto the respective stack until hitting `nullptr` — this positions each stack's top at the current smallest unvisited node.
- Compare the two tops. Pop and emit the smaller one (or `s1`'s top on a tie), then descend into that node's right subtree.
- Repeat until both stacks are empty and both current pointers are `nullptr`.

This is the classic two-iterator merge and runs in a single pass without extra sorting.

## Complexity Analysis

- **Time Complexity:** $O(m + n)$ — each node in both trees is pushed and popped exactly once.
- **Space Complexity:** $O(h_1 + h_2)$ — the stacks hold at most the heights of the two trees at any time, plus $O(m + n)$ for the output.

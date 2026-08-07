# 111. Minimum Depth of Binary Tree

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Tree, Depth-First Search, Breadth-First Search, Binary Tree |
| Date | August 7, 2026 |
| LeetCode Link | [https://leetcode.com/problems/minimum-depth-of-binary-tree/](https://leetcode.com/problems/minimum-depth-of-binary-tree/) |

## Intuition

The minimum depth is the distance from the root to the **nearest leaf** (a node with no children). The recursive solution handles four cases explicitly:

1. `root == null` → depth 0.
2. Both children are `null` → leaf node, depth 1.
3. Only the right child exists → `1 + minDepth(right)`. We must recurse into the existing child; treating the missing child as depth 0 would incorrectly report the root as a leaf.
4. Only the left child exists → `1 + minDepth(left)` (same reasoning).
5. Both children exist → `1 + min(minDepth(left), minDepth(right))`.

Cases 3 and 4 are the key difference from `maxDepth`: for minimum depth you cannot take `min` of two subtrees when one of them is absent, because an absent subtree isn't a path to a leaf.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — every node is visited once.
- **Space Complexity:** $O(h)$ — the call stack reaches at most $h$ frames where $h$ is the tree height; worst case $O(n)$ for a skewed tree.

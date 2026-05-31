# 98. Validate Binary Search Tree

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Tree, Depth-First Search, Binary Search Tree |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/validate-binary-search-tree/](https://leetcode.com/problems/validate-binary-search-tree/) |

## Intuition

A common mistake is checking only that each node is greater than its left child and less than its right child. This fails for cases like:

```
    5
   / \
  1   4
     / \
    3   6
```

Node 4's left child is 3, which satisfies `3 < 4`, but 3 is in the right subtree of 5 and must be `> 5` — a violation missed by local checks.

**Correct approach — Range propagation:**
Pass a valid range `(minVal, maxVal)` down the recursion. Every node must satisfy `minVal < node.val < maxVal`. When we recurse:
- **Left child:** the current node's value becomes the new upper bound (`maxVal = node.val`).
- **Right child:** the current node's value becomes the new lower bound (`minVal = node.val`).

This enforces the BST property globally, not just locally. We initialise with `(-∞, +∞)` at the root.

**Why strict inequalities:** A valid BST requires `left < node < right` (strictly), so equal values are not allowed.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each node is visited exactly once.
- **Space Complexity:** $O(h)$ — recursion stack depth equals the tree height $h$.

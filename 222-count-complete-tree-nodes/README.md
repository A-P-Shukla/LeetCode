# 222. Count Complete Tree Nodes

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Binary Search, Tree, Binary Tree |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-complete-tree-nodes/](https://leetcode.com/problems/count-complete-tree-nodes/) |

## Intuition

A naive DFS visits every node and returns $O(n)$ time. The problem asks for a solution better than $O(n)$, which requires exploiting the **complete tree** property.

**Perfect subtree shortcut:**
At any node, measure the depth going left all the way (`leftH`) and right all the way (`rightH`):
- If `leftH == rightH`: the subtree rooted here is a **perfect** binary tree. Its node count is $2^{leftH} - 1$, computed in $O(1)$. No further recursion needed.
- If `leftH != rightH`: the subtree is complete but not perfect. Recurse into both children.

**Why exactly one child is always perfect:** In a complete binary tree, the last level fills left to right. At any node, either the left subtree is perfect (last level of left subtree is full) or the right subtree is perfect (one level shorter than the left). This guarantees that at each recursive call, at least one of the two children is resolved in $O(\log n)$ without recursing further.

**Complexity derivation:** The recursion depth is $O(\log n)$ (tree height). At each level, we do $O(\log n)$ work to measure heights. Total: $O(\log^2 n)$.

## Complexity Analysis

- **Time Complexity:** $O(\log^2 n)$ — $O(\log n)$ levels of recursion, each requiring $O(\log n)$ to measure left and right heights.
- **Space Complexity:** $O(\log n)$ — the recursion stack depth equals the tree height.

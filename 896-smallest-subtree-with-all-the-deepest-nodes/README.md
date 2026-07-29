# 896. Smallest Subtree with all the Deepest Nodes

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Hash Table, Tree, Depth-First Search, Breadth-First Search, Binary Tree |
| Date | July 29, 2026 |
| LeetCode Link | [https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/](https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes/) |

## Intuition

The solution uses a single DFS that returns both the **depth** and the **LCA** (lowest common ancestor) of the deepest nodes simultaneously, avoiding the need for a separate depth-finding pass.

`dfs(node)` returns a pair `{depth, lca_of_deepest_nodes_in_subtree}`:
- **Null node:** depth 0, lca null.
- **Left depth > right depth:** the deepest nodes are all in the left subtree; propagate the left LCA.
- **Right depth > left depth:** propagate the right LCA.
- **Equal depths:** the deepest nodes span both subtrees; the current node is their LCA.

Depths are incremented by 1 at each level as the recursion unwinds.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each node is visited exactly once.
- **Space Complexity:** $O(h)$ — recursion stack depth where $h$ is the tree height.

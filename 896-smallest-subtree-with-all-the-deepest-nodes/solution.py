from typing import Optional, Tuple


class Solution:
    def subtreeWithAllDeepest(self, root: Optional[object]) -> Optional[object]:
        return self.dfs(root)[1]

    def dfs(self, node: Optional[object]) -> Tuple[int, Optional[object]]:
        if node is None:
            return (0, None)

        left_depth, left_lca = self.dfs(node.left)
        right_depth, right_lca = self.dfs(node.right)

        if left_depth == right_depth:
            return (left_depth + 1, node)
        elif left_depth > right_depth:
            return (left_depth + 1, left_lca)
        else:
            return (right_depth + 1, right_lca)

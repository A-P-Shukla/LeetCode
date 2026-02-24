from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumRootToLeaf(self, root: Optional[TreeNode]) -> int:
        return self._dfs(root, 0)

    def _dfs(self, node: Optional[TreeNode], current_sum: int) -> int:
        if node is None:
            return 0

        # Shift left by 1 (multiply by 2) and add current node's bit value
        current_sum = (current_sum << 1) | node.val

        # Leaf node: return the accumulated binary number
        if node.left is None and node.right is None:
            return current_sum

        # Recurse into both subtrees and sum results
        return self._dfs(node.left, current_sum) + self._dfs(node.right, current_sum)

from typing import Optional


class Solution:
    def rangeSumBST(self, root: Optional[object], low: int, high: int) -> int:
        total = 0

        def inorder(node):
            nonlocal total
            if node is None:
                return
            inorder(node.left)
            if low <= node.val <= high:
                total += node.val
            inorder(node.right)

        inorder(root)
        return total

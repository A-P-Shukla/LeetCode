from typing import Optional


class Solution:
    def searchBST(self, root: Optional[object], val: int) -> Optional[object]:
        ans = None

        def inorder(node):
            nonlocal ans
            if node is None:
                return
            inorder(node.left)
            if node.val == val:
                ans = node
            inorder(node.right)

        inorder(root)
        return ans

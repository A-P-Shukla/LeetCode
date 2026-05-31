from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findMode(self, root: Optional[TreeNode]) -> list[int]:
        result: list[int] = []
        cur_count = max_count = 0
        prev: Optional[TreeNode] = None

        def inorder(node: Optional[TreeNode]) -> None:
            nonlocal cur_count, max_count, prev
            if not node:
                return
            inorder(node.left)

            cur_count = cur_count + 1 if prev and prev.val == node.val else 1
            if cur_count > max_count:
                max_count = cur_count
                result.clear()
                result.append(node.val)
            elif cur_count == max_count:
                result.append(node.val)
            prev = node

            inorder(node.right)

        inorder(root)
        return result

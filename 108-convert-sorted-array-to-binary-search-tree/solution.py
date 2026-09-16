from typing import List, Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional['TreeNode']:
        def solve(l: int, h: int) -> Optional['TreeNode']:
            if l > h:
                return None
            mid = l + (h - l) // 2
            root = TreeNode(nums[mid])
            root.left = solve(l, mid - 1)
            root.right = solve(mid + 1, h)
            return root

        return solve(0, len(nums) - 1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def sortedListToBST(self, head: Optional['ListNode']) -> Optional['TreeNode']:
        if head is None:
            return None
        if head.next is None:
            return TreeNode(head.val)

        slow = head
        fast = head
        prev = slow

        while fast is not None and fast.next is not None:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        root = TreeNode(slow.val)
        prev.next = None
        root.left = self.sortedListToBST(head)
        root.right = self.sortedListToBST(slow.next)

        return root

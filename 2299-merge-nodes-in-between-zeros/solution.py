# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional


class Solution:
    def mergeNodes(self, head: Optional[object]) -> Optional[object]:
        # ListNode is provided by the LeetCode runtime
        dummy = ListNode(-1)  # noqa: F821
        ans = dummy
        curr = head.next

        while curr is not None:
            total = 0
            while curr.val != 0:
                total += curr.val
                curr = curr.next

            ans.next = ListNode(total)  # noqa: F821
            ans = ans.next
            curr = curr.next

        return dummy.next

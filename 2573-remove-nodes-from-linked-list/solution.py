# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional


class Solution:
    def removeNodes(self, head: Optional[object]) -> Optional[object]:
        stack = []
        curr = head
        while curr is not None:
            stack.append(curr)
            curr = curr.next

        curr = stack.pop()
        max_val = curr.val
        result_head = curr
        result_head.next = None

        while stack:
            curr = stack.pop()
            if curr.val < max_val:
                continue
            curr.next = result_head
            result_head = curr
            max_val = curr.val

        return result_head

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional


class Solution:
    def swapPairs(self, head: Optional[object]) -> Optional[object]:
        if not head:
            return head
        if not head.next:
            return head

        rest = self.swapPairs(head.next.next)
        new_head = head.next
        new_head.next = head
        head.next = rest
        return new_head

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def reverseBetween(self, head: Optional[object], left: int, right: int) -> Optional[object]:
        if head is None or head.next is None:
            return head

        ListNode = type('ListNode', (), {'val': -1, 'next': None})
        dummy = ListNode()
        dummy.next = head

        prev = dummy
        for _ in range(left - 1):
            prev = prev.next

        curr = prev.next

        for _ in range(right - left):
            temp = prev.next
            prev.next = curr.next
            curr.next = curr.next.next
            prev.next.next = temp

        return dummy.next

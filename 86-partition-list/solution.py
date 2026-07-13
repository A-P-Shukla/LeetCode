# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def partition(self, head: Optional[object], x: int) -> Optional[object]:
        ListNode = type('ListNode', (), {'val': 0, 'next': None})

        small_dummy = ListNode()
        large_dummy = ListNode()
        small_p = small_dummy
        large_p = large_dummy

        while head is not None:
            if head.val < x:
                small_p.next = head
                small_p = small_p.next
            else:
                large_p.next = head
                large_p = large_p.next
            head = head.next

        small_p.next = large_dummy.next
        large_p.next = None

        return small_dummy.next

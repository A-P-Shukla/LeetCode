# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def insertionSortList(self, head: Optional['ListNode']) -> Optional['ListNode']:
        if not head:
            return head

        swapped = True
        while swapped:
            swapped = False
            current = head
            while current.next:
                if current.next.val < current.val:
                    current.val, current.next.val = current.next.val, current.val
                    swapped = True
                current = current.next

        return head

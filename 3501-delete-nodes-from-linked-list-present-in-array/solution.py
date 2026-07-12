# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional

class Solution:
    def modifiedList(self, nums: list[int], head: Optional[object]) -> Optional[object]:
        banned = set(nums)
        dummy = type('ListNode', (), {'val': -1, 'next': None})()
        tail = dummy
        curr = head

        while curr is not None:
            if curr.val not in banned:
                tail.next = curr
                tail = tail.next
            curr = curr.next
            tail.next = None

        return dummy.next

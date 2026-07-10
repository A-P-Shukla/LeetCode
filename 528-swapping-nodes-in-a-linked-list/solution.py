# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def swapNodes(self, head: Optional[object], k: int) -> Optional[object]:
        first = head
        for _ in range(k - 1):
            first = first.next

        kth_first = first
        kth_end = head

        while first.next is not None:
            first = first.next
            kth_end = kth_end.next

        kth_first.val, kth_end.val = kth_end.val, kth_first.val

        return head

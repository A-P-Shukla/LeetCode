# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional


class Solution:
    def mergeInBetween(
        self,
        list1: 'ListNode',
        a: int,
        b: int,
        list2: 'ListNode',
    ) -> 'ListNode':
        ath = list1
        bth = list1

        for _ in range(1, a):
            ath = ath.next
        for _ in range(1, b + 1):
            bth = bth.next

        # advance to tail of list2
        temp = list2
        while temp.next is not None:
            temp = temp.next

        ath.next = list2
        temp.next = bth.next

        return list1

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from math import gcd
from typing import Optional


class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[object]) -> Optional[object]:
        curr = head

        while curr is not None and curr.next is not None:
            # ListNode is provided by the LeetCode runtime
            temp = ListNode(gcd(curr.val, curr.next.val), curr.next)  # noqa: F821
            curr.next = temp
            curr = temp.next

        return head

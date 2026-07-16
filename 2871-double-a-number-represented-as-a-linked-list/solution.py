# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional


class Solution:
    def _reverse(self, head: Optional[object]) -> Optional[object]:
        if head is None or head.next is None:
            return head
        last = self._reverse(head.next)
        head.next.next = head
        head.next = None
        return last

    def doubleIt(self, head: Optional[object]) -> Optional[object]:
        head = self._reverse(head)
        curr = head
        prev = None
        carry = 0

        while curr is not None:
            new_value = curr.val * 2 + carry
            curr.val = new_value % 10
            carry = 1 if new_value >= 10 else 0
            prev = curr
            curr = curr.next

        if carry:
            # ListNode is provided by the LeetCode runtime
            prev.next = ListNode(carry)  # noqa: F821

        return self._reverse(head)

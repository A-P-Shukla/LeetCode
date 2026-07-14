# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional


class Solution:
    def _reverse(self, head: Optional[object]) -> Optional[object]:
        if not head or not head.next:
            return head
        last = self._reverse(head.next)
        head.next.next = head
        head.next = None
        return last

    def isPalindrome(self, head: Optional[object]) -> bool:
        if not head or not head.next:
            return True

        # Count nodes
        count = 0
        temp = head
        while temp is not None:
            count += 1
            temp = temp.next

        # Advance to the midpoint
        mid = head
        for _ in range(count // 2):
            mid = mid.next

        # Reverse second half and compare
        rev = self._reverse(mid)
        temp1 = head

        while rev is not None:
            if rev.val != temp1.val:
                return False
            rev = rev.next
            temp1 = temp1.next

        return True

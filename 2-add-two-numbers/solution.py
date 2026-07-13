# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional


class Solution:
    def reverseLL(self, head: Optional['ListNode']) -> Optional['ListNode']:
        if not head or not head.next:
            return head
        last = self.reverseLL(head.next)
        head.next.next = head
        head.next = None
        return last

    def addTwoNumbers(self, l1: Optional['ListNode'], l2: Optional['ListNode']) -> Optional['ListNode']:
        carry = 0
        total = 0

        # Build result list in reverse (least-significant first)
        ans = ListNode()

        while l1 is not None or l2 is not None:
            if l1 is not None:
                total += l1.val
                l1 = l1.next
            if l2 is not None:
                total += l2.val
                l2 = l2.next

            ans.val = total % 10
            carry = total // 10

            new_node = ListNode(carry)
            new_node.next = ans
            ans = new_node
            total = carry

        return self.reverseLL(ans.next) if carry == 0 else self.reverseLL(ans)

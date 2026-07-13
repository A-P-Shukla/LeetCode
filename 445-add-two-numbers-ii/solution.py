# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def reverseLL(self, head: Optional[object]) -> Optional[object]:
        if not head or not head.next:
            return head
        last = self.reverseLL(head.next)
        head.next.next = head
        head.next = None
        return last

    def addTwoNumbers(self, l1: Optional[object], l2: Optional[object]) -> Optional[object]:
        ListNode = type(l1)

        l1 = self.reverseLL(l1)
        l2 = self.reverseLL(l2)

        carry = 0
        s = 0
        ans = ListNode()

        while l1 is not None or l2 is not None:
            if l1 is not None:
                s += l1.val
                l1 = l1.next
            if l2 is not None:
                s += l2.val
                l2 = l2.next
            ans.val = s % 10
            carry = s // 10
            new_node = ListNode(carry)
            new_node.next = ans
            ans = new_node
            s = carry

        return ans.next if carry == 0 else ans

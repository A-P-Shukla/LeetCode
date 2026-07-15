# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def reorderList(self, head: Optional['ListNode']) -> None:
        stack = []
        curr = head
        while curr:
            stack.append(curr)
            curr = curr.next

        k = len(stack) // 2
        curr = head

        while k:
            k -= 1
            top_node = stack.pop()
            temp = curr.next
            curr.next = top_node
            top_node.next = temp
            curr = temp

        curr.next = None

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import random
from typing import Optional


class Solution:
    def __init__(self, head: Optional[object]) -> None:
        self.head = head

    def getRandom(self) -> int:
        n = 0
        ans = 0
        node = self.head
        while node is not None:
            n += 1
            if random.randint(1, n) == n:
                ans = node.val
            node = node.next
        return ans


# Your Solution object will be instantiated and called as such:
# obj = Solution(head)
# param_1 = obj.getRandom()

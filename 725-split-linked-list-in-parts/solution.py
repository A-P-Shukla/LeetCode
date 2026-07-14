# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def splitListToParts(self, head: Optional[object], k: int) -> list[Optional[object]]:
        size = 0
        temp = head
        while temp is not None:
            size += 1
            temp = temp.next

        base_size = size // k
        extra = size % k

        output = []
        curr = head

        for i in range(k):
            if curr is None:
                output.append(None)
                continue

            output.append(curr)
            part_size = base_size + (1 if i < extra else 0)

            for _ in range(part_size - 1):
                curr = curr.next

            next_part = curr.next
            curr.next = None
            curr = next_part

        return output

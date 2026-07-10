# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional, List


class Solution:
    def _merge_two(self, l1: Optional[object], l2: Optional[object]) -> Optional[object]:
        if l2 is None:
            return l1
        if l1 is None:
            return l2
        if l1.val <= l2.val:
            l1.next = self._merge_two(l1.next, l2)
            return l1
        else:
            l2.next = self._merge_two(l1, l2.next)
            return l2

    def _partition_and_merge(self, start: int, end: int, lists: List[Optional[object]]) -> Optional[object]:
        if start > end:
            return None
        if start == end:
            return lists[start]
        mid = start + (end - start) // 2
        left = self._partition_and_merge(start, mid, lists)
        right = self._partition_and_merge(mid + 1, end, lists)
        return self._merge_two(left, right)

    def mergeKLists(self, lists: List[Optional[object]]) -> Optional[object]:
        k = len(lists)
        if k == 0:
            return None
        return self._partition_and_merge(0, k - 1, lists)

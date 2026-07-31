import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap: list[int] = []
        for n in nums:
            heapq.heappush(heap, n)

        n = 0
        for _ in range(len(nums) - k + 1):
            n = heapq.heappop(heap)

        return n

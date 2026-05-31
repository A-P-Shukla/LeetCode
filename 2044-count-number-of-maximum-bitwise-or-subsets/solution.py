from functools import reduce
from operator import or_


class Solution:
    def countMaxOrSubsets(self, nums: list[int]) -> int:
        max_or = reduce(or_, nums)
        n = len(nums)
        count = 0
        for mask in range(1, 1 << n):
            val = 0
            for i in range(n):
                if mask & (1 << i):
                    val |= nums[i]
            if val == max_or:
                count += 1
        return count

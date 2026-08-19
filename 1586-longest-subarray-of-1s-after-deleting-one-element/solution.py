from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0
        temp = []
        i = 0

        while i < n:
            if nums[i] == 1:
                count += 1
            else:
                temp.append(count)
                count = 0
            i += 1
        temp.append(count)

        if len(temp) == 1:
            return n - 1

        max_sum = 0
        for i in range(len(temp) - 1):
            max_sum = max(max_sum, temp[i] + temp[i + 1])

        return max_sum

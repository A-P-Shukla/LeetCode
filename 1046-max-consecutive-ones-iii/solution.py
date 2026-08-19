from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        n = len(nums)
        maxi = 0
        i = 0
        zero_count = 0

        for j in range(n):
            if nums[j] == 0:
                zero_count += 1

            while zero_count > k:
                if nums[i] == 0:
                    zero_count -= 1
                i += 1

            maxi = max(maxi, j - i + 1)

        return maxi

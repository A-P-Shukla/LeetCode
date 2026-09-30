from typing import List


class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        i = 0
        j = len(nums) - 1
        maxi = 0
        while i < j:
            maxi = max(nums[i] + nums[j], maxi)
            i += 1
            j -= 1
        return maxi

class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        n = len(nums)
        count_inc = sum(1 for i in range(1, n) if nums[i - 1] <= nums[i])
        count_dec = sum(1 for i in range(1, n) if nums[i - 1] >= nums[i])
        return count_inc == n - 1 or count_dec == n - 1

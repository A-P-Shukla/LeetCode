class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        ans = 0
        run = 0
        for x in nums:
            run = run + 1 if x == 0 else 0
            ans += run
        return ans

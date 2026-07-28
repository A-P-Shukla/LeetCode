from typing import List


class Solution:
    MOD = 10 ** 9 + 7

    def rev(self, num: int) -> int:
        ans = 0
        while num > 0:
            ans = ans * 10 + num % 10
            num //= 10
        return ans

    def countNicePairs(self, nums: List[int]) -> int:
        mp: dict[int, int] = {}
        result = 0

        for num in nums:
            diff = num - self.rev(num)
            result = (result + mp.get(diff, 0)) % self.MOD
            mp[diff] = mp.get(diff, 0) + 1

        return result

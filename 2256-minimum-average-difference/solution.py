from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n: int = len(nums)
        total: int = sum(nums)                       # total sum (fits in Python int)
        prefix: int = 0
        best_diff: int = float('inf')
        best_idx: int = 0

        for i, val in enumerate(nums):
            prefix += val
            left_avg = prefix // (i + 1)

            right_cnt = n - i - 1
            right_avg = 0
            if right_cnt:
                right_sum = total - prefix
                right_avg = right_sum // right_cnt

            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_idx = i

        return best_idx
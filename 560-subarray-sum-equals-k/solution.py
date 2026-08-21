from collections import defaultdict


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_count = defaultdict(int)
        prefix_count[0] = 1

        curr_sum = 0
        count = 0

        for num in nums:
            curr_sum += num
            count += prefix_count[curr_sum - k]
            prefix_count[curr_sum] += 1

        return count

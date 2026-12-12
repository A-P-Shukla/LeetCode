from typing import List

class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        M = 100_000  # allowed replacement magnitude
        nums.sort()  # O(n log n)

        # 1) original max product of any three elements
        # classic candidates after sorting
        cand1 = nums[0] * nums[1] * nums[2]
        cand2 = nums[-3] * nums[-2] * nums[-1]
        cand3 = nums[0] * nums[1] * nums[-1]
        orig_max = max(cand1, cand2, cand3)

        # 2) maximum absolute product of any two elements
        min1, min2 = nums[0], nums[1]
        max1, max2 = nums[-1], nums[-2]

        pair_max_abs = max(
            abs(min1 * min2),
            abs(max1 * max2),
            abs(min1 * max1)
        )

        # 3) final answer
        with_replace = pair_max_abs * M
        return max(orig_max, with_replace)
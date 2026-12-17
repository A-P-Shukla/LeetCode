from typing import List

class Solution:
    def longestArithmeticSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        forward = [0] * n          # longest arithmetic suffix ending at i
        backward = [0] * n         # longest arithmetic prefix starting at i

        forward[0] = 1
        forward[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                forward[i] = forward[i - 1] + 1
            else:
                forward[i] = 2

        backward[n - 1] = 1
        backward[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                backward[i] = backward[i + 1] + 1
            else:
                backward[i] = 2

        ans = max(forward)                     # no modification

        for i in range(n):
            left_len = forward[i - 1] if i > 0 else 0
            right_len = backward[i + 1] if i + 1 < n else 0

            # extend one side only
            if i > 0:
                ans = max(ans, left_len + 1)
            if i + 1 < n:
                ans = max(ans, right_len + 1)

            # attempt to merge left and right through changed element
            if i > 0 and i + 1 < n:
                if left_len >= 2 and right_len >= 2:
                    left_diff = nums[i - 1] - nums[i - 2]
                    right_diff = nums[i + 2] - nums[i + 1]
                    if left_diff == right_diff and (nums[i - 1] + nums[i + 1]) % 2 == 0:
                        ans = max(ans, left_len + 1 + right_len)
                else:
                    # at least one side length 1 -> always mergeable
                    ans = max(ans, left_len + 1 + right_len)

        return min(ans, n)    # cannot exceed total length
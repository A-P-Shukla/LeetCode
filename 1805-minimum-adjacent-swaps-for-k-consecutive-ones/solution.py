from typing import List


class Solution:
    def minMoves(self, nums: List[int], k: int) -> int:
        occur = [i for i, x in enumerate(nums) if x == 1]
        n = len(occur)

        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + occur[i]

        left = k // 2
        right = k - 1 - left
        saves = left * (left + 1) // 2 + right * (right + 1) // 2

        ans = float('inf')

        for i in range(n - k + 1):
            j = i + k - 1
            mid = i + k // 2

            left_sum = (mid - i) * occur[mid] - (prefix[mid] - prefix[i])
            right_sum = (prefix[j + 1] - prefix[mid + 1]) - (j - mid) * occur[mid]

            res = left_sum + right_sum - saves
            ans = min(ans, res)

        return int(ans)

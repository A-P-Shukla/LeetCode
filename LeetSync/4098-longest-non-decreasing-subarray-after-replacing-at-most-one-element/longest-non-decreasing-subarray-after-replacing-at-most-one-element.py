class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n

        left = [1] * n
        for i in range(1, n):
            left[i] = left[i - 1] + 1 if nums[i] >= nums[i - 1] else 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] + 1 if nums[i] <= nums[i + 1] else 1

        ans = max(left)

        for i in range(n):
            cand = 1
            if i > 0:
                cand = max(cand, left[i - 1] + 1)
            if i + 1 < n:
                cand = max(cand, right[i + 1] + 1)
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                cand = max(cand, left[i - 1] + 1 + right[i + 1])
            ans = max(ans, cand)

        return min(ans, n)

from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        left = [0] * n
        right = [0] * n
        sum_max = 0
        sum_min = 0

        # ---- Max contribution ----
        # previous greater (strict)
        stack: List[int] = []
        for i, v in enumerate(nums):
            while stack and nums[stack[-1]] <= v:
                stack.pop()
            left[i] = i + 1 if not stack else i - stack[-1]
            stack.append(i)

        stack.clear()
        # next greater or equal
        for i in range(n - 1, -1, -1):
            v = nums[i]
            while stack and nums[stack[-1]] < v:
                stack.pop()
            right[i] = n - i if not stack else stack[-1] - i
            stack.append(i)

        for i, v in enumerate(nums):
            sum_max += v * left[i] * right[i]

        # ---- Min contribution ----
        stack.clear()
        # previous less (strict)
        for i, v in enumerate(nums):
            while stack and nums[stack[-1]] >= v:
                stack.pop()
            left[i] = i + 1 if not stack else i - stack[-1]
            stack.append(i)

        stack.clear()
        # next less or equal
        for i in range(n - 1, -1, -1):
            v = nums[i]
            while stack and nums[stack[-1]] > v:
                stack.pop()
            right[i] = n - i if not stack else stack[-1] - i
            stack.append(i)

        for i, v in enumerate(nums):
            sum_min += v * left[i] * right[i]

        return sum_max - sum_min
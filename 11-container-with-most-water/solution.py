from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        ans = 0
        l = 0
        r = len(height) - 1

        while l < r:
            high = min(height[l], height[r])
            width = r - l
            ans = max(ans, high * width)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return ans

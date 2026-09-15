from typing import List


class Solution:
    def countHillValley(self, nums: List[int]) -> int:
        # Remove consecutive duplicates
        a = []
        for x in nums:
            if not a or a[-1] != x:
                a.append(x)

        count = 0
        for i in range(1, len(a) - 1):
            if (a[i] > a[i - 1] and a[i] > a[i + 1]) or \
               (a[i] < a[i - 1] and a[i] < a[i + 1]):
                count += 1

        return count

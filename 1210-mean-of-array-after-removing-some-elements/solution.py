from typing import List


class Solution:
    def trimMean(self, arr: List[int]) -> float:
        arr.sort()
        n = len(arr)
        rm = n // 20
        total = sum(arr[rm:n - rm])
        return total / (n - 2 * rm)

import math


class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: list[int]) -> int:
        def can_reduce(mid: int) -> bool:
            total = 0
            for wt in workerTimes:
                # Solve: wt * x*(x+1)/2 <= mid  =>  x = floor((-1 + sqrt(1 + 8*mid/wt)) / 2)
                x = int((-1 + math.sqrt(1 + 8 * mid / wt)) / 2)
                total += x
                if total >= mountainHeight:
                    return True
            return total >= mountainHeight

        low, high = 0, 10**16
        result = high

        while low <= high:
            mid = (low + high) // 2
            if can_reduce(mid):
                result = mid
                high = mid - 1
            else:
                low = mid + 1

        return result

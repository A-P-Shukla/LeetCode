from math import gcd
from typing import Callable

class Solution:
    # Helper to compute least common multiple safely
    @staticmethod
    def lcm(x: int, y: int) -> int:
        return x // gcd(x, y) * y

    # Count how many numbers <= limit are divisible by a, b or c
    @staticmethod
    def count(limit: int, a: int, b: int, c: int) -> int:
        ab = Solution.lcm(a, b)
        ac = Solution.lcm(a, c)
        bc = Solution.lcm(b, c)
        abc = Solution.lcm(ab, c)
        return (limit // a + limit // b + limit // c
                - limit // ab - limit // ac - limit // bc
                + limit // abc)

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        low, high = 1, 2_000_000_000  # inclusive upper bound from problem statement
        while low < high:
            mid = (low + high) // 2
            if Solution.count(mid, a, b, c) >= n:
                high = mid
            else:
                low = mid + 1
        return low
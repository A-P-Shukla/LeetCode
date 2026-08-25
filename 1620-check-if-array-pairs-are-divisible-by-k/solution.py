from typing import List


class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        mp: dict[int, int] = {}

        for x in arr:
            rem = (x % k + k) % k
            mp[rem] = mp.get(rem, 0) + 1

        if mp.get(0, 0) % 2 != 0:
            return False

        for rem in range(1, k):
            complement = k - rem
            if mp.get(rem, 0) != mp.get(complement, 0):
                return False

        return True

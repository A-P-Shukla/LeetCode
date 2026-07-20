from typing import List


class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        vec = [0] * 2001

        for x in arr:
            vec[x + 1000] += 1

        vec.sort()

        for i in range(1, 2001):
            if vec[i] != 0 and vec[i] == vec[i - 1]:
                return False

        return True

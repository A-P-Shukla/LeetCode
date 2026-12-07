from typing import List

class Solution:
    def minimumFoodBuckets(self, hamsters: str) -> int:
        n: int = len(hamsters)
        fed: List[bool] = [False] * n          # fed[i] == True  => hamster at i is already fed
        buckets: int = 0

        i: int = 0
        while i < n:
            if hamsters[i] != 'H' or fed[i]:
                i += 1
                continue

            # Try to place bucket on the right side first
            if i + 1 < n and hamsters[i + 1] == '.':
                buckets += 1
                fed[i] = True
                if i + 2 < n and hamsters[i + 2] == 'H':
                    fed[i + 2] = True
            # Otherwise, place on the left side
            elif i - 1 >= 0 and hamsters[i - 1] == '.':
                buckets += 1
                fed[i] = True
                if i - 2 >= 0 and hamsters[i - 2] == 'H':
                    fed[i - 2] = True
            else:
                return -1

            i += 1   # move to next position
        return buckets
from collections import Counter


class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if len(s) < k:
            return False
        odd_count = sum(v % 2 for v in Counter(s).values())
        return odd_count <= k

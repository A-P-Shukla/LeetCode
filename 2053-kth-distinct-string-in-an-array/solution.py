from typing import List
from collections import Counter

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        # Count frequencies in O(n)
        freq = Counter(arr)

        # Scan preserving original order
        distinct_seen = 0
        for s in arr:
            if freq[s] == 1:
                distinct_seen += 1
                if distinct_seen == k:
                    return s
        # Not enough distinct strings
        return ""
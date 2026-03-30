from collections import Counter


class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:
        # Characters at even indices can only swap among even indices,
        # and odd indices among odd indices.
        # So the multisets at even and odd positions must match independently.
        even1 = Counter(s1[i] for i in range(0, len(s1), 2))
        even2 = Counter(s2[i] for i in range(0, len(s2), 2))
        odd1 = Counter(s1[i] for i in range(1, len(s1), 2))
        odd2 = Counter(s2[i] for i in range(1, len(s2), 2))
        return even1 == even2 and odd1 == odd2

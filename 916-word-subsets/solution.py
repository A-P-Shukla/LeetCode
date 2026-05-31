from collections import Counter


class Solution:
    def wordSubsets(self, words1: list[str], words2: list[str]) -> list[str]:
        # Build the maximum frequency requirement across all words in words2
        need: Counter = Counter()
        for w in words2:
            need |= Counter(w)  # element-wise max

        return [w for w in words1 if not (need - Counter(w))]

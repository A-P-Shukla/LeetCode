class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq: List[int] = [0] * 26
        for ch in s:
            freq[ord(ch) - ord("a")] += 1

        counts = [f for f in freq if f > 0]

        if len(counts) <= k:
            return 0

        counts.sort()
        excess = len(counts) - k
        return sum(counts[:excess])

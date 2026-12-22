from typing import List

class Solution:
    def minDeletions(self, s: str, k: int) -> int:
        # Frequency of each letter
        freq: List[int] = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        # List of non‑zero frequencies
        counts = [f for f in freq if f > 0]

        # If distinct count already ≤ k, no deletions needed
        if len(counts) <= k:
            return 0

        # Delete characters with smallest frequencies first
        counts.sort()
        excess = len(counts) - k
        return sum(counts[:excess])
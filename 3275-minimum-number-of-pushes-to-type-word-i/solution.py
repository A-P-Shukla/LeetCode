class Solution:
    def minimumPushes(self, word: str) -> int:
        total_pushes = 0
        for i in range(len(word)):
            total_pushes += (i // 8) + 1
        return total_pushes

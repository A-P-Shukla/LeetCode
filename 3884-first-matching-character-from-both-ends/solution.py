class Solution:
    def firstMatchingCharacter(self, s: str) -> int:
        """
        Return the smallest index i where s[i] == s[len(s) - i - 1].
        If none exists, return -1.
        """
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
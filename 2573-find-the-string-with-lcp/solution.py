class Solution:
    def findTheString(self, lcp: list[list[int]]) -> str:
        n = len(lcp)
        word = [''] * n
        cur = 'a'

        # Greedy: assign the smallest available character
        for i in range(n):
            if word[i]:
                continue
            if cur > 'z':
                return ""
            # Propagate this character to all positions j where lcp[i][j] > 0
            for j in range(i, n):
                if lcp[i][j] > 0:
                    word[j] = cur
            cur = chr(ord(cur) + 1)

        # Verification: reconstruct expected LCP from the candidate string
        # and compare against the input matrix
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if word[i] == word[j]:
                    expected = 1 + (lcp[i + 1][j + 1] if i + 1 < n and j + 1 < n else 0)
                else:
                    expected = 0
                if lcp[i][j] != expected:
                    return ""

        return ''.join(word)

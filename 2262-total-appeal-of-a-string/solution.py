class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        left = [0] * n                       # i - prev
        last = [-1] * 26
        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            left[i] = i - last[idx]
            last[idx] = i

        ans = 0
        nxt = [n] * 26
        for i in range(n - 1, -1, -1):
            idx = ord(s[i]) - ord('a')
            right = nxt[idx] - i              # next - i
            ans += left[i] * right
            nxt[idx] = i
        return ans
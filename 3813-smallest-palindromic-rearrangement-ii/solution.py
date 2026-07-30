from math import comb

LIMIT = 1_000_001


class Solution:
    def _n_cr(self, n: int, r: int) -> int:
        if r > n:
            return 0
        r = min(r, n - r)
        ans = 1
        for i in range(1, r + 1):
            ans = ans * (n - i + 1) // i
            if ans >= LIMIT:
                return LIMIT
        return ans

    def _count_ways(self, half: list[int]) -> int:
        total = sum(half)
        ans = 1
        rem = total
        for x in half:
            if x == 0:
                continue
            ans *= self._n_cr(rem, x)
            if ans >= LIMIT:
                ans = LIMIT
            rem -= x
        return ans

    def smallestPalindrome(self, s: str, k: int) -> str:
        freq = [0] * 26
        for c in s:
            freq[ord(c) - ord('a')] += 1

        half = [f // 2 for f in freq]
        mid = "".join(chr(ord('a') + i) for i in range(26) if freq[i] % 2 != 0)

        if self._count_ways(half) < k:
            return ""

        length = sum(half)
        left = []

        for _ in range(length):
            for c in range(26):
                if half[c] == 0:
                    continue
                half[c] -= 1
                cnt = self._count_ways(half)
                if cnt >= k:
                    left.append(chr(ord('a') + c))
                    break
                else:
                    k -= cnt
                    half[c] += 1

        right = left[::-1]
        return "".join(left) + mid + "".join(right)

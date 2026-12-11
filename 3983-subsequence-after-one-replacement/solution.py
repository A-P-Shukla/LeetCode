from typing import List

class Solution:
    def isPossible(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # Single‑character s can always be changed to a character present in t
        if n == 1:
            return True

        pref: List[int] = [-1] * n   # earliest match indices
        suff: List[int] = [-1] * n   # latest match indices

        # Forward scan for earliest positions
        ti = 0
        for i in range(n):
            while ti < m and t[ti] != s[i]:
                ti += 1
            if ti == m:
                break
            pref[i] = ti
            ti += 1

        # Already a subsequence
        if pref[-1] != -1:
            return True

        # Backward scan for latest positions
        ti = m - 1
        for i in range(n - 1, -1, -1):
            while ti >= 0 and t[ti] != s[i]:
                ti -= 1
            if ti < 0:
                break
            suff[i] = ti
            ti -= 1

        # Test every possible replacement index k
        for k in range(n):
            left = -1 if k == 0 else pref[k - 1]
            if k != 0 and left == -1:
                continue  # prefix cannot be matched
            right = m if k == n - 1 else suff[k + 1]
            if k != n - 1 and right == -1:
                continue  # suffix cannot be matched
            if left < right:
                return True

        return False
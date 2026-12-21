from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        OFFSET = 400  # covers the whole possible diff range

        def parse_num(s: str, idx: int):
            """Return (value, next_index) for the maximal digit block starting at idx."""
            val = 0
            while idx < len(s) and s[idx].isdigit():
                val = val * 10 + int(s[idx])
                idx += 1
            return val, idx

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            """diff = (unmatched chars contributed by s1) - (unmatched chars from s2)"""
            if i == n and j == m:
                return diff == 0

            if diff > 0:                     # excess from s1, must consume s2
                if j >= m:
                    return False
                if s2[j].isdigit():
                    val, nxt = parse_num(s2, j)
                    return dfs(i, nxt, diff - val)
                else:  # letter
                    return dfs(i, j + 1, diff - 1)

            if diff < 0:                     # excess from s2, must consume s1
                if i >= n:
                    return False
                if s1[i].isdigit():
                    val, nxt = parse_num(s1, i)
                    return dfs(nxt, j, diff + val)
                else:
                    return dfs(i + 1, j, diff + 1)

            # diff == 0, strings aligned
            # Expand a number token on either side
            if i < n and s1[i].isdigit():
                val, nxt = parse_num(s1, i)
                if dfs(nxt, j, diff + val):
                    return True
            if j < m and s2[j].isdigit():
                val, nxt = parse_num(s2, j)
                if dfs(i, nxt, diff - val):
                    return True
            # Match equal letters
            if i < n and j < m and s1[i] == s2[j] and s1[i].isalpha():
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
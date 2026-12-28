from typing import List

class Solution:
    def minimumAdditionalLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)          # difference array for range additions

        # 1. Existing bulbs contribution
        for i, v in enumerate(lights):
            if v == 0:
                continue
            l = max(0, i - v)
            r = min(n - 1, i + v)
            diff[l] += 1
            if r + 1 < n:
                diff[r + 1] -= 1

        # 2. Build visibility array
        visible = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            visible[i] = cur > 0

        # 3. Scan gaps and sum required bulbs
        ans = 0
        i = 0
        while i < n:
            if visible[i]:
                i += 1
                continue
            start = i
            while i < n and not visible[i]:
                i += 1
            length = i - start
            ans += (length + 2) // 3   # ceil(length / 3)

        return ans
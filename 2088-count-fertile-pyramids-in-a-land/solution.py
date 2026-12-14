from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        down = [[0] * n for _ in range(m)]
        up = [[0] * n for _ in range(m)]

        # Downward pyramids (apex at top)
        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                if i == m - 1 or j == 0 or j == n - 1:
                    down[i][j] = 1
                else:
                    down[i][j] = 1 + min(down[i + 1][j - 1],
                                         down[i + 1][j],
                                         down[i + 1][j + 1])

        # Upward pyramids (apex at bottom)
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                if i == 0 or j == 0 or j == n - 1:
                    up[i][j] = 1
                else:
                    up[i][j] = 1 + min(up[i - 1][j - 1],
                                      up[i - 1][j],
                                      up[i - 1][j + 1])

        ans = 0
        for i in range(m):
            for j in range(n):
                ans += max(down[i][j] - 1, 0)
                ans += max(up[i][j] - 1, 0)

        return ans
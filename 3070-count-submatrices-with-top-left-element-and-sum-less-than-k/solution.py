class Solution:
    def countSubmatrices(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        prefix = [[0] * n for _ in range(m)]
        count = 0

        for i in range(m):
            for j in range(n):
                top = prefix[i - 1][j] if i > 0 else 0
                left = prefix[i][j - 1] if j > 0 else 0
                top_left = prefix[i - 1][j - 1] if i > 0 and j > 0 else 0

                prefix[i][j] = grid[i][j] + top + left - top_left

                if prefix[i][j] <= k:
                    count += 1
                else:
                    # All further columns in this row will also exceed k (non-negative grid)
                    break

        return count

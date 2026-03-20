class Solution:
    def calculateMinimumDifference(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        res_rows = m - k + 1
        res_cols = n - k + 1
        ans = [[0] * res_cols for _ in range(res_rows)]

        for r in range(res_rows):
            for c in range(res_cols):
                # Collect all elements in the k x k submatrix
                elements = sorted({
                    grid[r + i][c + j]
                    for i in range(k)
                    for j in range(k)
                })

                if len(elements) < 2:
                    ans[r][c] = 0
                else:
                    ans[r][c] = min(elements[i] - elements[i - 1] for i in range(1, len(elements)))

        return ans

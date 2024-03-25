class Solution:
    def equalSumPartition(self, grid: list[list[int]]) -> bool:
        m, n = len(grid), len(grid[0])
        total = sum(grid[i][j] for i in range(m) for j in range(n))

        if total % 2 != 0:
            return False

        target = total // 2

        # Check horizontal cuts (after row i, 0 <= i < m-1)
        running = 0
        for i in range(m - 1):
            running += sum(grid[i])
            if running == target:
                return True

        # Check vertical cuts (after column j, 0 <= j < n-1)
        col_sums = [sum(grid[i][j] for i in range(m)) for j in range(n)]
        running = 0
        for j in range(n - 1):
            running += col_sums[j]
            if running == target:
                return True

        return False

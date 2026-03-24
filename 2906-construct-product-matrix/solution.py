class Solution:
    def constructProductMatrix(self, grid: list[list[int]]) -> list[list[int]]:
        n, m = len(grid), len(grid[0])
        MOD = 12345
        p = [[0] * m for _ in range(n)]

        # Forward pass: store prefix products
        running = 1
        for i in range(n):
            for j in range(m):
                p[i][j] = running
                running = running * (grid[i][j] % MOD) % MOD

        # Backward pass: multiply by suffix products
        running = 1
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                p[i][j] = p[i][j] * running % MOD
                running = running * (grid[i][j] % MOD) % MOD

        return p

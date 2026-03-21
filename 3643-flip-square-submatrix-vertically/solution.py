class Solution:
    def flipData(self, grid: list[list[int]], x: int, y: int, k: int) -> list[list[int]]:
        top, bottom = x, x + k - 1

        # Two-pointer vertical flip within the submatrix column range [y, y+k)
        while top < bottom:
            for j in range(y, y + k):
                grid[top][j], grid[bottom][j] = grid[bottom][j], grid[top][j]
            top += 1
            bottom -= 1

        return grid

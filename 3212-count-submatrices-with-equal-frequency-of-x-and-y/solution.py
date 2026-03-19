class Solution:
    def numberOfSubmatrices(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])

        # col_x[j] and col_y[j] accumulate counts of 'X' and 'Y' in column j up to current row
        col_x = [0] * cols
        col_y = [0] * cols
        valid = 0

        for i in range(rows):
            cur_x = 0
            cur_y = 0
            for j in range(cols):
                if grid[i][j] == 'X':
                    col_x[j] += 1
                elif grid[i][j] == 'Y':
                    col_y[j] += 1

                # Accumulate 2D prefix sums horizontally
                cur_x += col_x[j]
                cur_y += col_y[j]

                # Valid if equal counts and at least one 'X'
                if cur_x > 0 and cur_x == cur_y:
                    valid += 1

        return valid

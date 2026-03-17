class Solution:
    def largestSubmatrix(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        max_area = 0

        # Step 1: Compute height of consecutive 1s ending at each cell (in-place)
        for i in range(1, m):
            for j in range(n):
                if matrix[i][j] == 1:
                    matrix[i][j] += matrix[i - 1][j]

        # Step 2: For each row, sort heights descending and compute max area
        for i in range(m):
            row = sorted(matrix[i], reverse=True)
            for j, h in enumerate(row):
                if h == 0:
                    break
                # Width is j+1 because columns are rearranged optimally
                max_area = max(max_area, h * (j + 1))

        return max_area

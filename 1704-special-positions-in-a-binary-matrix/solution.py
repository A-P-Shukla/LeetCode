class Solution:
    def numSpecial(self, mat: list[list[int]]) -> int:
        m, n = len(mat), len(mat[0])

        # Precompute row and column sums
        row_count = [sum(row) for row in mat]
        col_count = [sum(mat[i][j] for i in range(m)) for j in range(n)]

        special_count = 0
        for i in range(m):
            if row_count[i] != 1:
                continue
            for j in range(n):
                if mat[i][j] == 1 and col_count[j] == 1:
                    special_count += 1

        return special_count

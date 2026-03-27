class Solution:
    def findMatrixSimilarity(self, mat: list[list[int]], k: int) -> bool:
        m, n = len(mat), len(mat[0])
        k %= n

        # A shift of k leaves the matrix unchanged iff every element equals
        # the element k positions away (same logic for both left and right shifts)
        if k == 0:
            return True

        for i in range(m):
            for j in range(n):
                if mat[i][j] != mat[i][(j + k) % n]:
                    return False

        return True

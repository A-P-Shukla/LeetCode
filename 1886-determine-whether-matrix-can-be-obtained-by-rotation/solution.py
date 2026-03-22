class Solution:
    def findRotation(self, mat: list[list[int]], target: list[list[int]]) -> bool:
        def rotate_90_cw(matrix: list[list[int]]) -> list[list[int]]:
            """Returns a new matrix rotated 90 degrees clockwise."""
            n = len(matrix)
            # Transpose then reverse each row
            transposed = [[matrix[j][i] for j in range(n)] for i in range(n)]
            return [row[::-1] for row in transposed]

        current = mat
        for _ in range(4):
            if current == target:
                return True
            current = rotate_90_cw(current)

        return False

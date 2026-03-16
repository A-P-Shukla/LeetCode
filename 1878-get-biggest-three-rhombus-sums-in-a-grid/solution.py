import heapq


class Solution:
    def getBiggestThree(self, grid: list[list[int]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        # Use a min-heap of size 3 to track the top 3 distinct sums
        top_sums: set[int] = set()

        def add_sum(val: int) -> None:
            top_sums.add(val)
            # Keep only the 3 largest distinct values
            if len(top_sums) > 3:
                top_sums.discard(min(top_sums))

        for r in range(m):
            for c in range(n):
                # Radius 0: single cell
                add_sum(grid[r][c])

                # Expand rhombus outward
                for k in range(1, min(m, n)):
                    top_r = r - k
                    bottom_r = r + k
                    left_c = c - k
                    right_c = c + k

                    # Check bounds
                    if top_r < 0 or bottom_r >= m or left_c < 0 or right_c >= n:
                        break

                    current_sum = 0
                    for i in range(k):
                        # Top -> Right
                        current_sum += grid[top_r + i][c + i]
                        # Right -> Bottom
                        current_sum += grid[r + i][right_c - i]
                        # Bottom -> Left
                        current_sum += grid[bottom_r - i][c - i]
                        # Left -> Top
                        current_sum += grid[r - i][left_c + i]

                    add_sum(current_sum)

        return sorted(top_sums, reverse=True)

from collections import defaultdict
from typing import List


class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        count = 0
        n = len(grid)

        row_counts: dict[tuple, int] = defaultdict(int)
        for row in grid:
            row_counts[tuple(row)] += 1

        for c in range(n):
            col = tuple(grid[r][c] for r in range(n))
            count += row_counts[col]

        return count

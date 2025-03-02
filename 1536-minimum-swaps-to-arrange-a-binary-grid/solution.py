class Solution:
    def minSwaps(self, grid: list[list[int]]) -> int:
        n = len(grid)

        # Precompute trailing zeros for each row
        trailing_zeros = []
        for row in grid:
            count = 0
            for j in range(n - 1, -1, -1):
                if row[j] == 0:
                    count += 1
                else:
                    break
            trailing_zeros.append(count)

        total_swaps = 0
        for i in range(n):
            required = n - 1 - i
            found_idx = -1

            # Find the first row from position i onward that satisfies the requirement
            for j in range(i, n):
                if trailing_zeros[j] >= required:
                    found_idx = j
                    break

            if found_idx == -1:
                return -1

            # Bubble the found row up to position i
            total_swaps += found_idx - i
            val = trailing_zeros.pop(found_idx)
            trailing_zeros.insert(i, val)

        return total_swaps

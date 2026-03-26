from collections import Counter


class Solution:
    def check(self, grid: list[list[int]]) -> bool:
        m, n = len(grid), len(grid[0])
        total = sum(grid[i][j] for i in range(m) for j in range(n))
        total_map = Counter(grid[i][j] for i in range(m) for j in range(n))

        def can_equalize(s1: int, s2: int, left_map: Counter, right_map: Counter,
                         H: int, W: int) -> bool:
            """Check if we can remove one cell from the larger section to equalize."""
            if s1 == s2:
                return True
            if s1 > s2:
                v = s1 - s2
                if v > 100000:
                    return False
                if H > 1 and W > 1:
                    return v in left_map
                # 1D section: only endpoints can be removed
                return False  # handled per-case in caller
            else:
                v = s2 - s1
                if v > 100000:
                    return False
                if H > 1 and W > 1:
                    return v in right_map
                return False

        # --- Horizontal cuts ---
        s1 = 0
        left_map: Counter = Counter()
        right_map: Counter = Counter(total_map)

        for i in range(m - 1):
            for j in range(n):
                val = grid[i][j]
                left_map[val] += 1
                right_map[val] -= 1
                if right_map[val] == 0:
                    del right_map[val]
                s1 += val

            s2 = total - s1
            H_left, H_right = i + 1, m - 1 - i

            if s1 == s2:
                return True

            if s1 > s2:
                v = s1 - s2
                if v <= 100000:
                    if H_left > 1 and n > 1:
                        if v in left_map:
                            return True
                    elif H_left == 1 and n > 1:
                        if grid[0][0] == v or grid[0][n - 1] == v:
                            return True
                    elif H_left > 1 and n == 1:
                        if grid[0][0] == v or grid[i][0] == v:
                            return True
            else:
                v = s2 - s1
                if v <= 100000:
                    if H_right > 1 and n > 1:
                        if v in right_map:
                            return True
                    elif H_right == 1 and n > 1:
                        if grid[m - 1][0] == v or grid[m - 1][n - 1] == v:
                            return True
                    elif H_right > 1 and n == 1:
                        if grid[i + 1][0] == v or grid[m - 1][0] == v:
                            return True

        # --- Vertical cuts ---
        s1 = 0
        left_map = Counter()
        right_map = Counter(total_map)

        for j in range(n - 1):
            for i in range(m):
                val = grid[i][j]
                left_map[val] += 1
                right_map[val] -= 1
                if right_map[val] == 0:
                    del right_map[val]
                s1 += val

            s2 = total - s1
            W_left, W_right = j + 1, n - 1 - j

            if s1 == s2:
                return True

            if s1 > s2:
                v = s1 - s2
                if v <= 100000:
                    if m > 1 and W_left > 1:
                        if v in left_map:
                            return True
                    elif m == 1 and W_left > 1:
                        if grid[0][0] == v or grid[0][j] == v:
                            return True
                    elif m > 1 and W_left == 1:
                        if grid[0][0] == v or grid[m - 1][0] == v:
                            return True
            else:
                v = s2 - s1
                if v <= 100000:
                    if m > 1 and W_right > 1:
                        if v in right_map:
                            return True
                    elif m == 1 and W_right > 1:
                        if grid[0][j + 1] == v or grid[0][n - 1] == v:
                            return True
                    elif m > 1 and W_right == 1:
                        if grid[0][n - 1] == v or grid[m - 1][n - 1] == v:
                            return True

        return False

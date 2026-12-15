from typing import List

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        ans: List[List[int]] = []
        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    c2 = c
                    while c2 + 1 < n and land[r][c2 + 1] == 1:
                        c2 += 1
                    r2 = r
                    while r2 + 1 < m and land[r2 + 1][c] == 1:
                        r2 += 1
                    # Zero out the rectangle
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0
                    ans.append([r, c, r2, c2])
        return ans
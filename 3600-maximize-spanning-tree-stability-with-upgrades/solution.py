class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.comps = n

    def find(self, i: int) -> int:
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]  # path halving
            i = self.parent[i]
        return i

    def unite(self, i: int, j: int) -> bool:
        ri, rj = self.find(i), self.find(j)
        if ri == rj:
            return False
        if self.rank[ri] < self.rank[rj]:
            ri, rj = rj, ri
        self.parent[rj] = ri
        if self.rank[ri] == self.rank[rj]:
            self.rank[ri] += 1
        self.comps -= 1
        return True

    def copy(self) -> 'DSU':
        d = DSU.__new__(DSU)
        d.parent = self.parent[:]
        d.rank = self.rank[:]
        d.comps = self.comps
        return d


class Solution:
    def maxStability(self, n: int, edges: list[list[int]], k: int) -> int:
        must_edges = [(u, v, s) for u, v, s, must in edges if must == 1]
        opt_edges = [(u, v, s) for u, v, s, must in edges if must == 0]

        # Pre-build DSU with mandatory edges; detect cycles
        base_dsu = DSU(n)
        for u, v, s in must_edges:
            if not base_dsu.unite(u, v):
                return -1

        def check(X: int) -> bool:
            # All mandatory edges must meet the threshold
            if any(s < X for _, _, s in must_edges):
                return False

            dsu = base_dsu.copy()
            upgrades_used = 0

            # Add free optional edges (no upgrade needed)
            for u, v, s in opt_edges:
                if s >= X:
                    dsu.unite(u, v)

            # Add upgradeable optional edges (2*s >= X)
            for u, v, s in opt_edges:
                if s < X and 2 * s >= X:
                    if dsu.unite(u, v):
                        upgrades_used += 1

            return dsu.comps == 1 and upgrades_used <= k

        low, high, ans = 1, 200000, -1
        while low <= high:
            mid = (low + high) // 2
            if check(mid):
                ans = mid
                low = mid + 1
            else:
                high = mid - 1

        return ans

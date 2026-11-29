from typing import List

class UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def unite(self, a: int, b: int) -> None:
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]],
                      requests: List[List[int]]) -> List[bool]:
        uf = UnionFind(n)
        res: List[bool] = []
        for u, v in requests:
            ru, rv = uf.find(u), uf.find(v)
            ok = True
            if ru != rv:
                for x, y in restrictions:
                    rx, ry = uf.find(x), uf.find(y)
                    if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                        ok = False
                        break
            if ok:
                uf.unite(ru, rv)
                res.append(True)
            else:
                res.append(False)
        return res
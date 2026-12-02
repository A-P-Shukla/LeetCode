from collections import defaultdict
from typing import List

class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.sz = [1] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def unite(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.sz[ra] < self.sz[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.sz[ra] += self.sz[rb]

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        dsu = DSU(n)
        for a, b in pairs:
            dsu.unite(a, b)

        groups = defaultdict(list)  # root -> indices
        for i in range(n):
            root = dsu.find(i)
            groups[root].append(i)

        s_list = list(s)
        for idxs in groups.values():
            chars = [s_list[i] for i in idxs]
            idxs.sort()
            chars.sort()
            for i, ch in zip(idxs, chars):
                s_list[i] = ch

        return ''.join(s_list)
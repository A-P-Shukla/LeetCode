from typing import List
from collections import defaultdict


class Solution:
    def restoreArray(self, adjacentPairs: List[List[int]]) -> List[int]:
        adj: dict[int, list[int]] = defaultdict(list)

        for u, v in adjacentPairs:
            adj[u].append(v)
            adj[v].append(u)

        start = next(node for node, neighbors in adj.items() if len(neighbors) == 1)

        result: list[int] = []

        def dfs(u: int, prev: int) -> None:
            result.append(u)
            for v in adj[u]:
                if v != prev:
                    dfs(v, u)

        dfs(start, None)
        return result

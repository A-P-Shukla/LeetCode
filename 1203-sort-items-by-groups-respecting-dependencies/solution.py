from collections import deque
from typing import List


class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # 1. Assign a distinct group to each ungrouped item
        new_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = new_group_id
                new_group_id += 1
        total_groups = new_group_id  # m'

        # 2. Build adjacency lists and indegree counters
        item_adj: List[List[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_adj: List[List[int]] = [[] for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for i in range(n):
            for pre in beforeItems[i]:
                # item edge pre -> i
                item_adj[pre].append(i)
                item_indeg[i] += 1
                # cross‑group edge
                if group[pre] != group[i]:
                    group_adj[group[pre]].append(group[i])
                    group_indeg[group[i]] += 1

        # Helper: generic Kahn topological sort
        def kahn(v_cnt: int, adj: List[List[int]], indeg: List[int]) -> List[int]:
            indeg = indeg[:]                     # copy to avoid mutating input
            q = deque([v for v in range(v_cnt) if indeg[v] == 0])
            order = []
            while q:
                v = q.popleft()
                order.append(v)
                for nxt in adj[v]:
                    indeg[nxt] -= 1
                    if indeg[nxt] == 0:
                        q.append(nxt)
            return order

        # 3. Topological sort items
        item_order = kahn(n, item_adj, item_indeg)
        if len(item_order) != n:
            return []  # cycle among items

        # 4. Topological sort groups
        group_order = kahn(total_groups, group_adj, group_indeg)
        if len(group_order) != total_groups:
            return []  # cycle among groups

        # 5. Collect items per group respecting intra‑group order
        items_in_group: List[List[int]] = [[] for _ in range(total_groups)]
        for itm in item_order:
            items_in_group[group[itm]].append(itm)

        # 6. Build final answer
        answer: List[int] = []
        for g in group_order:
            answer.extend(items_in_group[g])
        return answer
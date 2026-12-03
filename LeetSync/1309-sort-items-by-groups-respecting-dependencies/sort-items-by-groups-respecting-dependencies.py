class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        new_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = new_group_id
                new_group_id += 1
        total_groups = new_group_id

        item_adj: List[List[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_adj: List[List[int]] = [[] for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for i in range(n):
            for pre in beforeItems[i]:
                item_adj[pre].append(i)
                item_indeg[i] += 1
                if group[pre] != group[i]:
                    group_adj[group[pre]].append(group[i])
                    group_indeg[group[i]] += 1

        def kahn(v_cnt: int, adj: List[List[int]], indeg: List[int]) -> List[int]:
            indeg = indeg[:]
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

        item_order = kahn(n, item_adj, item_indeg)
        if len(item_order) != n:
            return []

        group_order = kahn(total_groups, group_adj, group_indeg)
        if len(group_order) != total_groups:
            return []

        items_in_group: List[List[int]] = [[] for _ in range(total_groups)]
        for itm in item_order:
            items_in_group[group[itm]].append(itm)

        answer: List[int] = []
        for g in group_order:
            answer.extend(items_in_group[g])
        return answer
import heapq
from typing import List


class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        # idle heap: (weight, index)
        idle = [(servers[i], i) for i in range(len(servers))]
        heapq.heapify(idle)

        # busy heap: (finish_time, weight, index)
        busy: list[tuple[int, int, int]] = []

        m = len(tasks)
        ans = [0] * m

        for j in range(m):
            t = tasks[j]

            # free up servers that finished before or at time j
            while busy and busy[0][0] <= j:
                _, s, i = heapq.heappop(busy)
                heapq.heappush(idle, (s, i))

            if idle:
                s, i = heapq.heappop(idle)
                ans[j] = i
                heapq.heappush(busy, (j + t, s, i))
            else:
                w, s, i = heapq.heappop(busy)
                ans[j] = i
                heapq.heappush(busy, (w + t, s, i))

        return ans

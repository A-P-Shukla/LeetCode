from typing import List
from collections import defaultdict


class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda log: log[1])

        num_queries = len(queries)
        query_pairs = sorted(enumerate(queries), key=lambda p: p[1])

        server_request_count: dict[int, int] = defaultdict(int)
        result = [0] * num_queries

        left = 0
        right = 0

        for original_index, query_time in query_pairs:
            window_start = query_time - x

            # Expand right boundary to include all logs with timestamp <= query_time
            while right < len(logs) and logs[right][1] <= query_time:
                server_id = logs[right][0]
                server_request_count[server_id] += 1
                right += 1

            # Shrink left boundary to exclude logs with timestamp < window_start
            while left < len(logs) and logs[left][1] < window_start:
                server_id = logs[left][0]
                server_request_count[server_id] -= 1
                if server_request_count[server_id] == 0:
                    del server_request_count[server_id]
                left += 1

            result[original_index] = n - len(server_request_count)

        return result

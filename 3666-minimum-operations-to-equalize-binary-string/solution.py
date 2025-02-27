from collections import deque


class Solution:
    def minOperations(self, s: str, k: int) -> int:
        n = len(s)
        initial_zeros = s.count('0')

        if initial_zeros == 0:
            return 0

        # BFS over states: each state is the current count of zeros
        dist = [-1] * (n + 1)
        dist[initial_zeros] = 0

        # DSU to efficiently skip already-visited states with the same parity
        parent = list(range(n + 3))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        q: deque[int] = deque([initial_zeros])
        # Mark initial state as visited
        parent[initial_zeros] = find(initial_zeros + 2)

        while q:
            z = q.popleft()

            # Reachable next states: flip x zeros and (k-x) ones
            # z' = z + k - 2x, so z' in [|z-k|, min(z+k, 2n-z-k)] with same parity as z+k
            L = abs(z - k)
            R = min(z + k, 2 * n - z - k)

            i = find(L)
            while i <= R:
                dist[i] = dist[z] + 1
                if i == 0:
                    return dist[i]
                q.append(i)
                parent[i] = find(i + 2)
                i = find(i)

        return dist[0]

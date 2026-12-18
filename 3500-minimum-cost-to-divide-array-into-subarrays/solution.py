from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # Precompute prefix sums
        prefix_sum = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]
        
        # dp_prev[i] = min cost to partition first i elements into current number of subarrays
        INF = 10**18
        dp_prev = [INF] * (n + 1)
        
        # Base case: c = 1 (exactly one subarray)
        for i in range(1, n + 1):
            dp_prev[i] = (prefix_sum[i] + k) * prefix_cost[i]
        
        ans = dp_prev[n]
        
        # Iterate over number of subarrays from 2 to n
        for c in range(2, n + 1):
            dp_curr = [INF] * (n + 1)
            # Try all possible split points
            for i in range(c, n + 1):  # need at least c elements for c subarrays
                best = INF
                # j: end index of previous subarrays (j elements), so last subarray is [j, i-1]
                # j must be at least c-1 (can't have c-1 subarrays from > j elements)
                for j in range(c - 1, i):
                    if dp_prev[j] == INF:
                        continue
                    segment_cost = (prefix_sum[i] + k * c) * (prefix_cost[i] - prefix_cost[j])
                    total = dp_prev[j] + segment_cost
                    if total < best:
                        best = total
                if best < INF:
                    dp_curr[i] = best
            dp_prev = dp_curr
            if dp_prev[n] < ans:
                ans = dp_prev[n]
        
        return ans
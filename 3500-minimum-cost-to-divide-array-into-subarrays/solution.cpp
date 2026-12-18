#include <vector>
#include <algorithm>
#include <climits>

using namespace std;

class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        const int n = nums.size();
        
        // Precompute prefix sums: S[i] = sum of nums[0..i-1], C[i] = sum of cost[0..i-1]
        vector<long long> prefixSum(n + 1, 0);
        vector<long long> prefixCost(n + 1, 0);
        for (int i = 0; i < n; ++i) {
            prefixSum[i + 1] = prefixSum[i] + nums[i];
            prefixCost[i + 1] = prefixCost[i] + cost[i];
        }
        
        // dp_prev[i] = min cost to partition first i elements into current number of subarrays
        vector<long long> dp_prev(n + 1, LLONG_MAX);
        vector<long long> dp_curr(n + 1, LLONG_MAX);
        
        long long ans = LLONG_MAX;
        
        // Base case: c = 1 (exactly one subarray)
        for (int i = 1; i <= n; ++i) {
            dp_prev[i] = (prefixSum[i] + k) * prefixCost[i];
            ans = min(ans, dp_prev[i]);
        }
        
        // Iterate over number of subarrays from 2 to n
        for (int c = 2; c <= n; ++c) {
            // dp_curr[i] for partitioning first i elements into c subarrays
            fill(dp_curr.begin(), dp_curr.end(), LLONG_MAX);
            
            // Try all possible split points
            for (int i = c; i <= n; ++i) { // need at least c elements for c subarrays
                long long best = LLONG_MAX;
                // j: end index of previous subarrays (j elements), so last subarray is [j, i-1]
                for (int j = c - 1; j < i; ++j) {
                    if (dp_prev[j] == LLONG_MAX) continue;
                    long long segment_cost = (prefixSum[i] + k * c) * (prefixCost[i] - prefixCost[j]);
                    long long total = dp_prev[j] + segment_cost;
                    if (total < best) {
                        best = total;
                    }
                }
                if (best != LLONG_MAX) {
                    dp_curr[i] = best;
                    if (c == n) { // partition into n subarrays: each single element
                        ans = min(ans, dp_curr[i]);
                    }
                }
            }
            
            // Update dp_prev for next iteration
            dp_prev.swap(dp_curr);
            
            // If we computed for all elements, update answer
            if (dp_prev[n] != LLONG_MAX) {
                ans = min(ans, dp_prev[n]);
            }
        }
        
        return ans;
    }
};
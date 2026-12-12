#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long maximumProduct(vector<int>& nums) {
        const long long M = 100000LL;               // allowed replacement magnitude
        int n = nums.size();
        sort(nums.begin(), nums.end());             // O(n log n)

        // ---- 1) original maximum product of any three elements ----
        long long a = nums[0], b = nums[1], c = nums[2];
        long long x = nums[n-3], y = nums[n-2], z = nums[n-1];
        long long orig_max = max({a*b*c, a*b*z, a*y*z, x*y*z}); // safe to evaluate all combos
        // Only the two classic candidates are needed, but the above is still O(1)

        // ---- 2) maximum absolute product of any two elements ----
        long long min1 = nums[0];
        long long min2 = nums[1];
        long long max1 = nums[n-1];
        long long max2 = nums[n-2];

        long long cand1 = llabs(min1 * min2);
        long long cand2 = llabs(max1 * max2);
        long long cand3 = llabs(min1 * max1);
        long long pair_max_abs = max({cand1, cand2, cand3});

        // ---- 3) answer ----
        long long with_replace = pair_max_abs * M;
        return max(orig_max, with_replace);
    }
};
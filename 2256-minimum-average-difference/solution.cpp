#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        int n = nums.size();
        long long total = 0;
        for (int v : nums) total += v;                 // total sum as 64‑bit

        long long prefix = 0;
        long long bestDiff = LLONG_MAX;
        int bestIdx = 0;

        for (int i = 0; i < n; ++i) {
            prefix += nums[i];                         // sum of first i+1 elements
            long long leftAvg = prefix / (i + 1);      // floor division

            int rightCnt = n - i - 1;
            long long rightAvg = 0;
            if (rightCnt > 0) {
                long long rightSum = total - prefix;
                rightAvg = rightSum / rightCnt;
            }

            long long diff = llabs(leftAvg - rightAvg);
            if (diff < bestDiff) {
                bestDiff = diff;
                bestIdx = i;
            }
        }
        return bestIdx;
    }
};
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestNonDecreasingSubarray(vector<int>& nums) {
        int n = nums.size();
        if (n == 0) return 0;
        if (n == 1) return 1;

        vector<int> left(n), right(n);
        left[0] = 1;
        for (int i = 1; i < n; ++i) {
            left[i] = (nums[i] >= nums[i - 1]) ? left[i - 1] + 1 : 1;
        }

        right[n - 1] = 1;
        for (int i = n - 2; i >= 0; --i) {
            right[i] = (nums[i] <= nums[i + 1]) ? right[i + 1] + 1 : 1;
        }

        int ans = 1;
        for (int i = 0; i < n; ++i) {
            ans = max(ans, left[i]);            // no replacement
        }

        for (int i = 0; i < n; ++i) {
            int cand = 1; // replace at i and keep only this element
            if (i > 0) cand = max(cand, left[i - 1] + 1);
            if (i + 1 < n) cand = max(cand, right[i + 1] + 1);
            if (i > 0 && i + 1 < n && nums[i - 1] <= nums[i + 1]) {
                cand = max(cand, left[i - 1] + 1 + right[i + 1]);
            }
            ans = max(ans, cand);
        }

        return min(ans, n); // cannot exceed array length
    }
};
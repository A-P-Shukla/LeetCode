#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestArithmeticSubarray(vector<int>& nums) {
        int n = nums.size();
        if (n <= 2) return n;               // any two elements are arithmetic

        vector<int> forward(n), backward(n);
        // forward[i]: length of longest arithmetic subarray ending at i
        forward[0] = 1;
        forward[1] = 2;
        for (int i = 2; i < n; ++i) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2])
                forward[i] = forward[i - 1] + 1;
            else
                forward[i] = 2;
        }

        // backward[i]: length of longest arithmetic subarray starting at i
        backward[n - 1] = 1;
        backward[n - 2] = 2;
        for (int i = n - 3; i >= 0; --i) {
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1])
                backward[i] = backward[i + 1] + 1;
            else
                backward[i] = 2;
        }

        int ans = 0;
        for (int len : forward) ans = max(ans, len);   // no change scenario

        // try changing each position i
        for (int i = 0; i < n; ++i) {
            int leftLen = (i > 0) ? forward[i - 1] : 0;
            int rightLen = (i + 1 < n) ? backward[i + 1] : 0;

            // extend only one side
            if (i > 0) ans = max(ans, leftLen + 1);
            if (i + 1 < n) ans = max(ans, rightLen + 1);

            // try to merge left and right through changed element
            if (i > 0 && i + 1 < n) {
                if (leftLen >= 2 && rightLen >= 2) {
                    int leftDiff = nums[i - 1] - nums[i - 2];
                    int rightDiff = nums[i + 2] - nums[i + 1];
                    if (leftDiff == rightDiff && ((nums[i - 1] + nums[i + 1]) & 1) == 0) {
                        ans = max(ans, leftLen + 1 + rightLen);
                    } else {
                        // cannot merge both, keep best of single‑side extensions already handled
                    }
                } else {
                    // at least one side has length 1 → we can always merge
                    ans = max(ans, leftLen + 1 + rightLen);
                }
            }
        }

        return min(ans, n);   // cannot exceed array length
    }
};
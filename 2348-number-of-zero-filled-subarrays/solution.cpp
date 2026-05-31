#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Counts subarrays filled entirely with zeros.
     * A run of k consecutive zeros contributes k*(k+1)/2 zero-filled subarrays.
     * We accumulate this incrementally: each new zero extends all previous subarrays
     * by one and adds one new length-1 subarray, so we add the current run length.
     */
    long long zeroFilledSubarray(vector<int>& nums) {
        long long ans = 0;
        int runLen = 0;
        for (int x : nums) {
            runLen = (x == 0) ? runLen + 1 : 0;
            ans += runLen;
        }
        return ans;
    }
};

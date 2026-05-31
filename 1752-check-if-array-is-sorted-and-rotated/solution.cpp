#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Checks if nums could be a sorted array rotated some number of positions.
     * A sorted-and-rotated array has at most one "drop" (where nums[i-1] > nums[i]),
     * including the wrap-around from the last element to the first.
     */
    bool check(vector<int>& nums) {
        int drops = 0;
        int n = nums.size();
        for (int i = 1; i < n; ++i)
            if (nums[i - 1] > nums[i]) ++drops;
        if (nums[n - 1] > nums[0]) ++drops;
        return drops <= 1;
    }
};

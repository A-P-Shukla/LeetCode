#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Sorts an array of 0s, 1s, and 2s in-place in one pass.
     * Dutch National Flag algorithm: three pointers low, mid, high.
     */
    void sortColors(vector<int>& nums) {
        int low = 0, mid = 0, high = (int)nums.size() - 1;
        while (mid <= high) {
            if (nums[mid] == 0) {
                swap(nums[low++], nums[mid++]);
            } else if (nums[mid] == 1) {
                ++mid;
            } else {
                swap(nums[mid], nums[high--]);
            }
        }
    }
};

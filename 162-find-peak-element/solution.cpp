#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Finds a peak element index using binary search in O(log n).
     * A peak is an element strictly greater than its neighbours.
     */
    int findPeakElement(vector<int>& nums) {
        int low = 0, high = (int)nums.size() - 1;
        while (low < high) {
            int mid = low + (high - low) / 2;
            if (nums[mid] > nums[mid + 1])
                high = mid;       // peak is on the left (including mid)
            else
                low = mid + 1;    // peak is on the right
        }
        return low;
    }
};

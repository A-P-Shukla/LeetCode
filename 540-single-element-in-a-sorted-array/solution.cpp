#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Finds the single non-duplicate element in O(log n).
     * In a sorted array of pairs, before the single element pairs occupy
     * even-odd index positions; after it they shift to odd-even.
     */
    int singleNonDuplicate(vector<int>& nums) {
        int low = 0, high = (int)nums.size() - 1;
        while (low < high) {
            int mid = low + (high - low) / 2;
            if (mid % 2 == 1) --mid; // ensure mid is even
            if (nums[mid] == nums[mid + 1])
                low = mid + 2; // single element is to the right
            else
                high = mid;    // single element is at mid or to the left
        }
        return nums[low];
    }
};

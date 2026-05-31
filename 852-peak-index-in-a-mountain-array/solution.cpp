#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Finds the peak index in a mountain array using binary search.
     */
    int peakIndexInMountainArray(vector<int>& arr) {
        int low = 0, high = (int)arr.size() - 1;
        while (low < high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] < arr[mid + 1])
                low = mid + 1;  // ascending — peak is to the right
            else
                high = mid;     // descending — peak is at mid or left
        }
        return low;
    }
};

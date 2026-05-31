#include <vector>
#include <climits>

using namespace std;

class Solution {
public:
    /**
     * @brief Returns true if there exist indices i < j < k with nums[i] < nums[j] < nums[k].
     * Greedy: track the smallest first element and the smallest second element seen so far.
     */
    bool increasingTriplet(vector<int>& nums) {
        int first = INT_MAX, second = INT_MAX;
        for (int num : nums) {
            if (num <= first)       first = num;
            else if (num <= second) second = num;
            else                    return true; // found third element
        }
        return false;
    }
};

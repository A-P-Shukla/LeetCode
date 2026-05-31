#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Counts subsets whose bitwise OR equals the maximum possible OR.
     * The maximum OR is the OR of all elements. We enumerate all 2^n subsets
     * using bitmasks and count those that achieve this maximum.
     */
    int countMaxOrSubsets(vector<int>& nums) {
        int n = nums.size();
        int maxOr = 0;
        for (int x : nums) maxOr |= x;

        int count = 0;
        for (int mask = 1; mask < (1 << n); ++mask) {
            int orVal = 0;
            for (int i = 0; i < n; ++i)
                if (mask & (1 << i)) orVal |= nums[i];
            if (orVal == maxOr) ++count;
        }
        return count;
    }
};

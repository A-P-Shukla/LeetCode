#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Moves all zeroes to the end while maintaining relative order of non-zero elements.
     * Uses a slow pointer that tracks the next position for a non-zero element.
     */
    void moveZeroes(vector<int>& nums) {
        int insertPos = 0;
        for (int num : nums) {
            if (num != 0) nums[insertPos++] = num;
        }
        while (insertPos < (int)nums.size()) nums[insertPos++] = 0;
    }
};

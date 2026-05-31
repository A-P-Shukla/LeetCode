#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Finds the duplicate number using Floyd's cycle detection on the array.
     * Treats each value as a "next pointer": index i points to nums[i].
     * The duplicate creates a cycle; its entry point is the duplicate.
     */
    int findDuplicate(vector<int>& nums) {
        int slow = nums[0], fast = nums[0];

        // Phase 1: find meeting point inside cycle
        do {
            slow = nums[slow];
            fast = nums[nums[fast]];
        } while (slow != fast);

        // Phase 2: find cycle entry (the duplicate)
        slow = nums[0];
        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }
        return slow;
    }
};

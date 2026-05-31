#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Merges nums2 into nums1 in-place by filling from the back.
     * Avoids overwriting unprocessed elements by starting from the largest values.
     */
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        int p1 = m - 1, p2 = n - 1, p = m + n - 1;
        while (p1 >= 0 && p2 >= 0) {
            nums1[p--] = (nums1[p1] > nums2[p2]) ? nums1[p1--] : nums2[p2--];
        }
        // Copy remaining elements from nums2 (nums1 elements are already in place)
        while (p2 >= 0) {
            nums1[p--] = nums2[p2--];
        }
    }
};

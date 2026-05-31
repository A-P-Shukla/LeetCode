#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Rearranges array so positives and negatives alternate, starting with positive.
     * Uses two pointers: pos tracks the next even index, neg the next odd index.
     */
    vector<int> rearrangeArray(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n);
        int pos = 0, neg = 1;
        for (int x : nums) {
            if (x > 0) { ans[pos] = x; pos += 2; }
            else        { ans[neg] = x; neg += 2; }
        }
        return ans;
    }
};

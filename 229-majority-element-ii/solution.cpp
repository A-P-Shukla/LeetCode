#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Finds all elements appearing more than n/3 times.
     * Boyer-Moore Voting extended to two candidates (at most 2 such elements exist).
     */
    vector<int> majorityElement(vector<int>& nums) {
        int cand1 = 0, cand2 = 1, cnt1 = 0, cnt2 = 0;

        for (int n : nums) {
            if (n == cand1)       ++cnt1;
            else if (n == cand2)  ++cnt2;
            else if (cnt1 == 0)   { cand1 = n; cnt1 = 1; }
            else if (cnt2 == 0)   { cand2 = n; cnt2 = 1; }
            else                  { --cnt1; --cnt2; }
        }

        cnt1 = cnt2 = 0;
        for (int n : nums) {
            if (n == cand1) ++cnt1;
            else if (n == cand2) ++cnt2;
        }

        vector<int> result;
        int threshold = (int)nums.size() / 3;
        if (cnt1 > threshold) result.push_back(cand1);
        if (cnt2 > threshold) result.push_back(cand2);
        return result;
    }
};

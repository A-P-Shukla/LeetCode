#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Counts pairs whose total duration is divisible by 60.
     * For each song with remainder r, we need a previous song with remainder (60-r)%60.
     */
    int numPairsDivisibleBy60(vector<int>& time) {
        int count[60] = {};
        int ans = 0;
        for (int t : time) {
            int r = t % 60;
            ans += count[(60 - r) % 60];
            ++count[r];
        }
        return ans;
    }
};

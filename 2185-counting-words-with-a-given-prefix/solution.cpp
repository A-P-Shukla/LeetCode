#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    /**
     * @brief Counts words that start with the given prefix.
     */
    int prefixCount(vector<string>& words, string pref) {
        int count = 0;
        for (const string& w : words)
            if (w.compare(0, pref.size(), pref) == 0) ++count;
        return count;
    }
};

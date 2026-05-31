#include <string>

using namespace std;

class Solution {
public:
    /**
     * @brief Checks if s is a subsequence of t using two pointers.
     */
    bool isSubsequence(string s, string t) {
        int i = 0, j = 0;
        while (i < (int)s.size() && j < (int)t.size()) {
            if (s[i] == t[j]) ++i;
            ++j;
        }
        return i == (int)s.size();
    }
};

#include <string>
#include <vector>

using namespace std;

class Solution {
public:
    /**
     * @brief Checks if s can be rearranged into exactly k palindrome strings.
     * A palindrome can have at most one character with an odd frequency.
     * So we need: oddCount <= k <= s.length().
     */
    bool canConstruct(string s, int k) {
        if ((int)s.size() < k) return false;
        int freq[26] = {};
        for (char c : s) ++freq[c - 'a'];
        int oddCount = 0;
        for (int f : freq) oddCount += (f % 2);
        return oddCount <= k;
    }
};

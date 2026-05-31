#include <string>

using namespace std;

class Solution {
public:
    /**
     * @brief Checks if s can become a palindrome by removing at most one character.
     */
    bool validPalindrome(string s) {
        int i = 0, j = (int)s.size() - 1;
        while (i < j) {
            if (s[i] != s[j])
                return isPalin(s, i + 1, j) || isPalin(s, i, j - 1);
            ++i; --j;
        }
        return true;
    }

private:
    bool isPalin(const string& s, int i, int j) {
        while (i < j) {
            if (s[i++] != s[j--]) return false;
        }
        return true;
    }
};

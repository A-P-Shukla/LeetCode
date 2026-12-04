class Solution {
public:
    // Returns the smallest index i such that s[i] == s[n - i - 1],
    // or -1 if no such index exists.
    int firstMatchingCharacter(const std::string& s) {
        int n = static_cast<int>(s.size());
        for (int i = 0; i < n; ++i) {
            if (s[i] == s[n - i - 1])
                return i;
        }
        return -1;
    }
};
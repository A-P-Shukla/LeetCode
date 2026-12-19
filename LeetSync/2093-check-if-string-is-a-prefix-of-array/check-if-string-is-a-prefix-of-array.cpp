class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        int i = 0;

        for (const string& word : words) {
            if (i + word.length() > s.length()) {
                return false;
            }
            if (s.substr(i, word.length()) != word) {
                return false;
            }

            i += word.length();

            if (i == s.length()) {
                return true;
            }
        }

        return false;
    }
};
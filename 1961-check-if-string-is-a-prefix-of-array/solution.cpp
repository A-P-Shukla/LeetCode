class Solution {
public:
    bool isPrefixString(const string& s, const vector<string>& words) {
        int i = 0;  // Pointer to current position in s
        
        for (const string& word : words) {
            // Check if remaining characters in s start with current word
            if (i + word.length() > s.length()) {
                return false;
            }
            
            // Compare word with substring of s starting at position i
            if (s.substr(i, word.length()) != word) {
                return false;
            }
            
            // Advance pointer
            i += word.length();
            
            // If we've matched the entire string, return true
            if (i == s.length()) {
                return true;
            }
        }
        
        // If we've processed all words but haven't matched entire s
        return false;
    }
};
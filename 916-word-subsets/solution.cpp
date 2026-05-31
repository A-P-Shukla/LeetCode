#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    /**
     * @brief Returns all words in words1 that are universal (superset of every word in words2).
     * Precomputes the max frequency needed for each character across all words2.
     */
    vector<string> wordSubsets(vector<string>& words1, vector<string>& words2) {
        int need[26] = {};
        for (const string& w : words2) {
            int freq[26] = {};
            for (char c : w) ++freq[c - 'a'];
            for (int i = 0; i < 26; ++i) need[i] = max(need[i], freq[i]);
        }

        vector<string> result;
        for (const string& w : words1) {
            int freq[26] = {};
            for (char c : w) ++freq[c - 'a'];
            bool universal = true;
            for (int i = 0; i < 26; ++i) {
                if (freq[i] < need[i]) { universal = false; break; }
            }
            if (universal) result.push_back(w);
        }
        return result;
    }
};

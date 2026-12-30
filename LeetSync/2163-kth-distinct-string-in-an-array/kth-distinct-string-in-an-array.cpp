class Solution {
public:
    string kthDistinct(vector<string>& arr, int k) {
        unordered_map<string, int> freq;
        freq.reserve(arr.size() * 2);
        for (const string& s : arr) {
            ++freq[s];
        }

        int distinctSeen = 0;
        for (const string& s : arr) {
            if (freq[s] == 1) {
                ++distinctSeen;
                if (distinctSeen == k) {
                    return s;
                }
            }
        }
        return "";
    }
};
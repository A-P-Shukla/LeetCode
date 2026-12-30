#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string kthDistinct(vector<string>& arr, int k) {
        unordered_map<string, int> freq;
        freq.reserve(arr.size() * 2);
        // First pass: count occurrences of each string.
        for (const string& s : arr) {
            ++freq[s];
        }

        // Second pass: find the k-th string with frequency 1.
        int distinctSeen = 0;
        for (const string& s : arr) {
            if (freq[s] == 1) {
                ++distinctSeen;
                if (distinctSeen == k) {
                    return s;
                }
            }
        }
        // Fewer than k distinct strings.
        return "";
    }
};
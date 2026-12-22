#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minDeletions(string s, int k) {
        // Count frequencies of each lowercase letter
        array<int, 26> freq{};
        for (char c : s) ++freq[c - 'a'];

        // Collect non‑zero frequencies
        vector<int> counts;
        for (int f : freq) if (f > 0) counts.push_back(f);

        // Already within limit
        if ((int)counts.size() <= k) return 0;

        // Sort ascending to delete smallest frequencies first
        sort(counts.begin(), counts.end());

        int deletions = 0;
        int excess = (int)counts.size() - k;            // number of distinct chars to remove
        for (int i = 0; i < excess; ++i) deletions += counts[i];
        return deletions;
    }
};
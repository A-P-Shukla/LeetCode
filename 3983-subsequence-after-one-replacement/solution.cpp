#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPossible(string s, string t) {
        int n = (int)s.size(), m = (int)t.size();
        // Edge case: length 1 – we can replace it with any character that appears in t
        if (n == 1) return true;

        vector<int> pref(n, -1);          // earliest match positions
        vector<int> suff(n, -1);          // latest match positions

        // forward scan – earliest positions
        int ti = 0;
        for (int i = 0; i < n && ti < m; ++i) {
            while (ti < m && t[ti] != s[i]) ++ti;
            if (ti == m) break;
            pref[i] = ti;
            ++ti; // move past matched character
        }

        // if whole s matched, already a subsequence
        if (pref[n - 1] != -1) return true;

        // backward scan – latest positions
        ti = m - 1;
        for (int i = n - 1; i >= 0 && ti >= 0; --i) {
            while (ti >= 0 && t[ti] != s[i]) --ti;
            if (ti < 0) break;
            suff[i] = ti;
            --ti;
        }

        // try every possible replacement position k
        for (int k = 0; k < n; ++k) {
            // prefix up to k-1 must be matched
            int leftPos = (k == 0) ? -1 : pref[k - 1];
            if (k != 0 && leftPos == -1) continue; // prefix impossible

            // suffix from k+1 must be matched
            int rightPos = (k == n - 1) ? m : suff[k + 1];
            if (k != n - 1 && rightPos == -1) continue; // suffix impossible

            if (leftPos < rightPos) return true;
        }
        return false;
    }
};
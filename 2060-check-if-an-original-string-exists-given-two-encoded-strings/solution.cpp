#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool possiblyEquals(string s1, string s2) {
        const int n = s1.size(), m = s2.size();
        const int OFFSET = 400;                     // enough for all possible diffs
        unordered_set<long long> visited;           // encode (i,j,diff) into a 64‑bit key

        // Helper: parse maximal consecutive digits starting at pos, return {value, nextPos}
        auto parseNum = [&](const string& s, int pos) {
            int val = 0;
            while (pos < (int)s.size() && isdigit(s[pos])) {
                val = val * 10 + (s[pos] - '0');
                ++pos;
            }
            return pair<int,int>{val, pos};
        };

        function<bool(int,int,int)> dfs = [&](int i, int j, int diff) -> bool {
            if (i == n && j == m) return diff == 0;
            long long key = ((long long)i << 24) | ((long long)j << 12) | (diff + OFFSET);
            if (visited.count(key)) return false;
            visited.insert(key);

            if (diff > 0) {                     // excess letters from s1, must consume from s2
                if (j >= m) return false;
                if (isdigit(s2[j])) {
                    auto [val, nxt] = parseNum(s2, j);
                    // number token represents 'val' letters, decreasing diff
                    if (dfs(i, nxt, diff - val)) return true;
                } else { // letter
                    if (dfs(i, j + 1, diff - 1)) return true;
                }
            } else if (diff < 0) {              // excess letters from s2, consume from s1
                if (i >= n) return false;
                if (isdigit(s1[i])) {
                    auto [val, nxt] = parseNum(s1, i);
                    if (dfs(nxt, j, diff + val)) return true;
                } else {
                    if (dfs(i + 1, j, diff + 1)) return true;
                }
            } else { // diff == 0, strings are aligned
                // Try to consume a number token on either side, creating imbalance
                if (i < n && isdigit(s1[i])) {
                    auto [val, nxt] = parseNum(s1, i);
                    if (dfs(nxt, j, diff + val)) return true;
                }
                if (j < m && isdigit(s2[j])) {
                    auto [val, nxt] = parseNum(s2, j);
                    if (dfs(i, nxt, diff - val)) return true;
                }
                // Match equal letters
                if (i < n && j < m && isalpha(s1[i]) && isalpha(s2[j]) && s1[i] == s2[j]) {
                    if (dfs(i + 1, j + 1, 0)) return true;
                }
            }
            return false;
        };

        return dfs(0, 0, 0);
    }
};
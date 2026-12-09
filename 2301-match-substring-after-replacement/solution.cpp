#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        // Build map: old -> set of possible new chars
        unordered_map<char, unordered_set<char>> allow;
        for (const auto& p : mappings) {
            char oldc = p[0], newc = p[1];
            allow[oldc].insert(newc);
        }

        int n = s.size(), m = sub.size();
        if (m > n) return false;

        for (int start = 0; start <= n - m; ++start) {
            bool ok = true;
            for (int j = 0; j < m; ++j) {
                char sc = s[start + j];
                char pc = sub[j];
                if (sc == pc) continue;
                auto it = allow.find(pc);
                if (it == allow.end() || it->second.find(sc) == it->second.end()) {
                    ok = false;
                    break;
                }
            }
            if (ok) return true;
        }
        return false;
    }
};
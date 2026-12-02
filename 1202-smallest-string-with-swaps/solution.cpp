#include <bits/stdc++.h>
using namespace std;

class DSU {
public:
    vector<int> parent, sz;
    DSU(int n = 0) { init(n); }
    void init(int n) {
        parent.resize(n);
        sz.assign(n, 1);
        iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]);
        return parent[x];
    }
    void unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (sz[a] < sz[b]) swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
    }
};

class Solution {
public:
    string smallestStringWithSwaps(string s, vector<vector<int>>& pairs) {
        int n = s.size();
        DSU dsu(n);
        for (const auto& p : pairs) {
            dsu.unite(p[0], p[1]);
        }

        // Map root -> list of indices in that component
        unordered_map<int, vector<int>> groups;
        groups.reserve(n);
        for (int i = 0; i < n; ++i) {
            int r = dsu.find(i);
            groups[r].push_back(i);
        }

        // For each component, sort indices and characters, then reassign
        string res = s;
        for (auto& [root, idxs] : groups) {
            vector<char> chars;
            chars.reserve(idxs.size());
            for (int idx : idxs) chars.push_back(s[idx]);

            sort(idxs.begin(), idxs.end());
            sort(chars.begin(), chars.end());

            for (size_t i = 0; i < idxs.size(); ++i) {
                res[idxs[i]] = chars[i];
            }
        }
        return res;
    }
};
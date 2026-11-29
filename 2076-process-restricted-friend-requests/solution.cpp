#include <bits/stdc++.h>
using namespace std;

class UnionFind {
public:
    vector<int> parent, rank;
    UnionFind(int n) : parent(n), rank(n, 0) {
        iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]);
        return parent[x];
    }
    void unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return;
        if (rank[a] < rank[b]) swap(a, b);
        parent[b] = a;
        if (rank[a] == rank[b]) ++rank[a];
    }
};

class Solution {
public:
    vector<bool> friendRequests(int n, vector<vector<int>>& restrictions,
                                vector<vector<int>>& requests) {
        UnionFind uf(n);
        vector<bool> ans;
        for (auto &req : requests) {
            int u = req[0], v = req[1];
            int ru = uf.find(u), rv = uf.find(v);
            bool ok = true;
            if (ru != rv) {
                for (auto &res : restrictions) {
                    int x = res[0], y = res[1];
                    int rx = uf.find(x), ry = uf.find(y);
                    // If merging ru and rv would connect x and y, reject
                    if ((rx == ru && ry == rv) || (rx == rv && ry == ru)) {
                        ok = false;
                        break;
                    }
                }
            }
            if (ok) {
                uf.unite(ru, rv);
                ans.push_back(true);
            } else {
                ans.push_back(false);
            }
        }
        return ans;
    }
};
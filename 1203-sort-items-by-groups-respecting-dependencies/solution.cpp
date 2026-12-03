#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> sortItems(int n, int m, vector<int>& group, vector<vector<int>>& beforeItems) {
        // 1. Assign unique groups to items with group == -1
        int newGroupId = m;
        for (int i = 0; i < n; ++i) {
            if (group[i] == -1) group[i] = newGroupId++;
        }
        int totalGroups = newGroupId; // m' in the analysis

        // 2. Build graphs
        vector<vector<int>> itemAdj(n);
        vector<int> itemIndeg(n, 0);
        vector<vector<int>> groupAdj(totalGroups);
        vector<int> groupIndeg(totalGroups, 0);

        for (int i = 0; i < n; ++i) {
            for (int pre : beforeItems[i]) {
                // item edge pre -> i
                itemAdj[pre].push_back(i);
                ++itemIndeg[i];
                // group edge if cross‑group
                if (group[pre] != group[i]) {
                    groupAdj[group[pre]].push_back(group[i]);
                    ++groupIndeg[group[i]];
                }
            }
        }

        // 3. Topological sort for items
        auto topoSort = [&](int V, const vector<vector<int>>& adj, const vector<int>& indeg) -> vector<int> {
            vector<int> indegree = indeg; // copy
            queue<int> q;
            for (int v = 0; v < V; ++v)
                if (indegree[v] == 0) q.push(v);
            vector<int> order;
            order.reserve(V);
            while (!q.empty()) {
                int v = q.front(); q.pop();
                order.push_back(v);
                for (int nxt : adj[v]) {
                    if (--indegree[nxt] == 0) q.push(nxt);
                }
            }
            return order;
        };

        vector<int> itemOrder = topoSort(n, itemAdj, itemIndeg);
        if ((int)itemOrder.size() != n) return {}; // cycle among items

        vector<int> groupOrder = topoSort(totalGroups, groupAdj, groupIndeg);
        if ((int)groupOrder.size() != totalGroups) return {}; // cycle among groups

        // 4. Gather items per group preserving intra‑group order
        vector<vector<int>> itemsInGroup(totalGroups);
        for (int item : itemOrder) {
            itemsInGroup[group[item]].push_back(item);
        }

        // 5. Assemble final answer
        vector<int> answer;
        answer.reserve(n);
        for (int g : groupOrder) {
            for (int item : itemsInGroup[g]) answer.push_back(item);
        }
        return answer;
    }
};
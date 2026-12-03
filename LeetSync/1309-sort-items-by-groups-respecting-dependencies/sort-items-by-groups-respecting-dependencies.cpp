class Solution {
public:
    vector<int> sortItems(int n, int m, vector<int>& group, vector<vector<int>>& beforeItems) {
        int newGroupId = m;
        for (int i = 0; i < n; ++i) {
            if (group[i] == -1) group[i] = newGroupId++;
        }
        int totalGroups = newGroupId;
        vector<vector<int>> itemAdj(n);
        vector<int> itemIndeg(n, 0);
        vector<vector<int>> groupAdj(totalGroups);
        vector<int> groupIndeg(totalGroups, 0);

        for (int i = 0; i < n; ++i) {
            for (int pre : beforeItems[i]) {
                itemAdj[pre].push_back(i);
                ++itemIndeg[i];
                if (group[pre] != group[i]) {
                    groupAdj[group[pre]].push_back(group[i]);
                    ++groupIndeg[group[i]];
                }
            }
        }

        auto topoSort = [&](int V, const vector<vector<int>>& adj, const vector<int>& indeg) -> vector<int> {
            vector<int> indegree = indeg; 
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
        if ((int)itemOrder.size() != n) return {}; 

        vector<int> groupOrder = topoSort(totalGroups, groupAdj, groupIndeg);
        if ((int)groupOrder.size() != totalGroups) return {};
        vector<vector<int>> itemsInGroup(totalGroups);
        for (int item : itemOrder) {
            itemsInGroup[group[item]].push_back(item);
        }

        vector<int> answer;
        answer.reserve(n);
        for (int g : groupOrder) {
            for (int item : itemsInGroup[g]) answer.push_back(item);
        }
        return answer;
    }
};
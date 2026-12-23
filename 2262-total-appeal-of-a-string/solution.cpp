#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long appealSum(const string& s) {
        int n = s.size();
        vector<long long> leftDist(n);          // (i - prev)
        int lastPos[26];
        fill(begin(lastPos), end(lastPos), -1);
        for (int i = 0; i < n; ++i) {
            int c = s[i] - 'a';
            leftDist[i] = i - lastPos[c];
            lastPos[c] = i;
        }

        long long ans = 0;
        int nextPos[26];
        fill(begin(nextPos), end(nextPos), n);
        for (int i = n - 1; i >= 0; --i) {
            int c = s[i] - 'a';
            long long rightDist = nextPos[c] - i;   // (next - i)
            ans += leftDist[i] * rightDist;
            nextPos[c] = i;
        }
        return ans;
    }
};
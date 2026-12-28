#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minimumAdditionalLights(vector<int>& lights) {
        int n = lights.size();
        vector<int> diff(n + 1, 0);               // difference array for range adds

        // 1. Mark coverage of existing bulbs
        for (int i = 0; i < n; ++i) {
            int v = lights[i];
            if (v == 0) continue;
            int l = max(0, i - v);
            int r = min(n - 1, i + v);
            diff[l] += 1;
            if (r + 1 < n) diff[r + 1] -= 1;
        }

        // 2. Build visibility boolean array
        vector<char> visible(n, 0);
        int cur = 0;
        for (int i = 0; i < n; ++i) {
            cur += diff[i];
            visible[i] = (cur > 0);
        }

        // 3. Scan gaps and compute required additional bulbs
        long long answer = 0;
        int i = 0;
        while (i < n) {
            if (visible[i]) { ++i; continue; }

            // start of a gap
            int start = i;
            while (i < n && !visible[i]) ++i;
            int len = i - start;                 // length of the gap
            answer += (len + 2) / 3;             // ceil(len / 3)
        }

        return static_cast<int>(answer);
    }
};
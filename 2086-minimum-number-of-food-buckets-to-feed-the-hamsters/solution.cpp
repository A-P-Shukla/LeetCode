#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minimumFoodBuckets(string hamsters) {
        int n = hamsters.size();
        vector<bool> fed(n, false);          // tracks whether a hamster is already fed
        int buckets = 0;

        for (int i = 0; i < n; ++i) {
            if (hamsters[i] != 'H' || fed[i]) continue;   // skip empties or already fed hamsters

            // Try to place bucket to the right
            if (i + 1 < n && hamsters[i + 1] == '.') {
                ++buckets;                     // place bucket at i+1
                fed[i] = true;                 // current hamster is fed
                // Bucket also feeds hamster at i+2, if any
                if (i + 2 < n && hamsters[i + 2] == 'H')
                    fed[i + 2] = true;
            }
            // Otherwise, try left side
            else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
                ++buckets;                     // place bucket at i-1
                fed[i] = true;
                // Bucket also feeds hamster at i-2, if any
                if (i - 2 >= 0 && hamsters[i - 2] == 'H')
                    fed[i - 2] = true;
            }
            // No empty neighbor => impossible
            else {
                return -1;
            }
        }
        return buckets;
    }
};
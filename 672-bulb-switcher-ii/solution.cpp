#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int flipLights(int n, int presses) {
        // Only the first three bulbs matter
        n = min(n, 3);
        if (presses == 0) return 1;               // all on
        if (n == 1) {
            // With a single bulb, only two configurations ever appear
            return 2;
        }
        if (n == 2) {
            if (presses == 1) return 3;
            // presses >= 2 collapses to the same 4 configurations
            return 4;
        }
        // n >= 3
        if (presses == 1) return 4;
        if (presses == 2) return 7;
        // presses >= 3
        return 8;
    }
};
#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    // Returns the number of bulbs that remain on after n rounds.
    // Equivalent to floor(sqrt(n)).
    int bulbSwitch(int n) {
        // Convert to double for sqrt, then truncate to integer.
        // For n up to 1e9 double precision is exact enough.
        return static_cast<int>(std::sqrt(static_cast<double>(n)));
    }
};
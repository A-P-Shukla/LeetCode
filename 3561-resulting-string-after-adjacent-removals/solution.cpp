#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    // Returns the final string after repeatedly removing leftmost consecutive pairs.
    string removeAdjacent(string s) {
        string stk;                     // acts as a stack; back() is the top
        for (char c : s) {
            if (!stk.empty() && consecutive(stk.back(), c)) {
                stk.pop_back();         // remove the pair (top, c)
            } else {
                stk.push_back(c);       // keep current character
            }
        }
        return stk;
    }

private:
    // Two lowercase letters are consecutive in the circular alphabet
    // iff their absolute difference is 1 or they are 'a'/'z' pair.
    static bool consecutive(char a, char b) {
        int diff = abs(a - b);
        return diff == 1 || diff == 25; // 25 == |'a'-'z'|
    }
};
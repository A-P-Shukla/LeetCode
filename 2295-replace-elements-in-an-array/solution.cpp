#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        // Map each value to its current index
        unordered_map<int, int> pos;
        pos.reserve(nums.size() * 2);
        for (int i = 0; i < (int)nums.size(); ++i) {
            pos[nums[i]] = i;
        }

        // Apply each operation in O(1)
        for (const auto& op : operations) {
            int oldVal = op[0];
            int newVal = op[1];
            int idx = pos[oldVal];           // guaranteed to exist
            nums[idx] = newVal;               // replace in array
            pos.erase(oldVal);                // remove old mapping
            pos[newVal] = idx;                // insert new mapping
        }
        return nums;
    }
};
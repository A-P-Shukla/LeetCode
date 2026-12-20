#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        int n = nums.size();
        vector<long long> left(n), right(n);
        long long sumMax = 0, sumMin = 0;

        // ---- Max contribution ----
        // previous greater (strict)
        stack<int> st;
        for (int i = 0; i < n; ++i) {
            while (!st.empty() && nums[st.top()] <= nums[i]) st.pop();
            left[i] = st.empty() ? i + 1 : i - st.top();
            st.push(i);
        }
        while (!st.empty()) st.pop();
        // next greater or equal
        for (int i = n - 1; i >= 0; --i) {
            while (!st.empty() && nums[st.top()] < nums[i]) st.pop();
            right[i] = st.empty() ? n - i : st.top() - i;
            st.push(i);
        }
        for (int i = 0; i < n; ++i)
            sumMax += static_cast<long long>(nums[i]) * left[i] * right[i];

        // ---- Min contribution ----
        while (!st.empty()) st.pop();
        // previous less (strict)
        for (int i = 0; i < n; ++i) {
            while (!st.empty() && nums[st.top()] >= nums[i]) st.pop();
            left[i] = st.empty() ? i + 1 : i - st.top();
            st.push(i);
        }
        while (!st.empty()) st.pop();
        // next less or equal
        for (int i = n - 1; i >= 0; --i) {
            while (!st.empty() && nums[st.top()] > nums[i]) st.pop();
            right[i] = st.empty() ? n - i : st.top() - i;
            st.push(i);
        }
        for (int i = 0; i < n; ++i)
            sumMin += static_cast<long long>(nums[i]) * left[i] * right[i];

        return sumMax - sumMin;
    }
};
class Solution {
public:
    int minDeletion(string s, int k) {
        array<int, 26> freq{};
        for (char c : s)
            ++freq[c - 'a'];

        vector<int> counts;
        for (int f : freq)
            if (f > 0)
                counts.push_back(f);

        if ((int)counts.size() <= k)
            return 0;

        sort(counts.begin(), counts.end());

        int deletions = 0;
        int excess = (int)counts.size() - k;
        for (int i = 0; i < excess; ++i)
            deletions += counts[i];
        return deletions;
    }
};
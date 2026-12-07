class Solution {
public:
    int minimumBuckets(string hamsters) {
        int n = hamsters.size();
        vector<bool> fed(n, false);          
        int buckets = 0;

        for (int i = 0; i < n; ++i) {
            if (hamsters[i] != 'H' || fed[i]) continue;   
            if (i + 1 < n && hamsters[i + 1] == '.') {
                ++buckets;                     
                fed[i] = true;                
                if (i + 2 < n && hamsters[i + 2] == 'H')
                    fed[i + 2] = true;
            }
            else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
                ++buckets;                     
                fed[i] = true;
                if (i - 2 >= 0 && hamsters[i - 2] == 'H')
                    fed[i - 2] = true;
            }
            else {
                return -1;
            }
        }
        return buckets;
    }
};
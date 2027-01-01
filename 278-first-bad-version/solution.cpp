class VersionControl {
public:
    // The API is already defined for the online judge.
    // bool isBadVersion(int version);
};

class Solution : public VersionControl {
public:
    int firstBadVersion(int n) {
        int left = 1;
        int right = n;
        while (left < right) {
            // Prevent overflow: use long long for the sum, then cast back.
            int mid = left + (right - left) / 2;
            if (isBadVersion(mid)) {
                // mid could be the first bad version.
                right = mid;
            } else {
                // All versions up to mid are good; search right half.
                left = mid + 1;
            }
        }
        return left; // left == right == first bad version
    }
};
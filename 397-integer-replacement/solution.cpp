class Solution {
public:
    /**
     * @brief Finds minimum steps to reduce n to 1.
     * If even: divide by 2. If odd: choose +1 or -1 based on the next bit
     * (prefer making the number divisible by 4, except for n==3).
     */
    int integerReplacement(long long n) {
        int steps = 0;
        while (n > 1) {
            if (n % 2 == 0) {
                n >>= 1;
            } else if (n == 3 || ((n >> 1) & 1) == 0) {
                --n;
            } else {
                ++n;
            }
            ++steps;
        }
        return steps;
    }
};

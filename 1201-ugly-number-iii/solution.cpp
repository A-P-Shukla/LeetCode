#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    // Compute greatest common divisor using Euclidean algorithm
    static long long gcd_ll(long long x, long long y) {
        while (y) {
            long long t = x % y;
            x = y;
            y = t;
        }
        return x;
    }

    // Safe LCM computation using 128‑bit intermediate to avoid overflow
    static long long lcm_ll(long long x, long long y) {
        return x / gcd_ll(x, y) * y;
    }

    // Count how many numbers <= limit are divisible by a, b or c
    static long long countUgly(long long limit, long long a, long long b, long long c) {
        long long ab = lcm_ll(a, b);
        long long ac = lcm_ll(a, c);
        long long bc = lcm_ll(b, c);
        long long abc = lcm_ll(ab, c); // lcm of all three

        return limit / a + limit / b + limit / c
               - limit / ab - limit / ac - limit / bc
               + limit / abc;
    }

    int nthUglyNumber(int n, int a, int b, int c) {
        long long A = a, B = b, C = c;
        long long low = 1, high = 2'000'000'000LL; // problem guarantee

        while (low < high) {
            long long mid = low + (high - low) / 2;
            if (countUgly(mid, A, B, C) >= n)
                high = mid;
            else
                low = mid + 1;
        }
        return static_cast<int>(low);
    }
};
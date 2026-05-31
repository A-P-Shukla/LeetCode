class Solution {
public:
    /**
     * @brief Determines if n is a happy number using Floyd's cycle detection.
     * A happy number eventually reaches 1; an unhappy number cycles.
     */
    bool isHappy(int n) {
        int slow = n, fast = sumOfSquares(n);
        while (fast != 1 && slow != fast) {
            slow = sumOfSquares(slow);
            fast = sumOfSquares(sumOfSquares(fast));
        }
        return fast == 1;
    }

private:
    int sumOfSquares(int n) {
        int sum = 0;
        while (n > 0) {
            int d = n % 10;
            sum += d * d;
            n /= 10;
        }
        return sum;
    }
};

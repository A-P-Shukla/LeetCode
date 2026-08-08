class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0

        is_prime = [True] * n
        is_prime[0] = False
        is_prime[1] = False

        num = 2
        while num * num < n:
            if is_prime[num]:
                for i in range(num * num, n, num):
                    is_prime[i] = False
            num += 1

        return sum(is_prime[2:])

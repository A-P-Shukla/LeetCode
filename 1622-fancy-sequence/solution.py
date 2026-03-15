MOD = 10**9 + 7


class Fancy:
    def __init__(self):
        self._nums: list[int] = []
        self._multiplier: int = 1
        self._increment: int = 0

    def _mod_pow(self, base: int, exp: int) -> int:
        """Fast modular exponentiation."""
        result = 1
        base %= MOD
        while exp > 0:
            if exp & 1:
                result = result * base % MOD
            base = base * base % MOD
            exp >>= 1
        return result

    def _mod_inverse(self, n: int) -> int:
        """Modular inverse via Fermat's Little Theorem (MOD is prime)."""
        return self._mod_pow(n, MOD - 2)

    def append(self, val: int) -> None:
        # Store the normalized value x such that (multiplier * x + increment) % MOD == val
        x = (val - self._increment + MOD) % MOD
        x = x * self._mod_inverse(self._multiplier) % MOD
        self._nums.append(x)

    def addAll(self, inc: int) -> None:
        self._increment = (self._increment + inc) % MOD

    def multAll(self, m: int) -> None:
        self._multiplier = self._multiplier * m % MOD
        self._increment = self._increment * m % MOD

    def getIndex(self, idx: int) -> int:
        if idx >= len(self._nums):
            return -1
        return (self._nums[idx] * self._multiplier + self._increment) % MOD

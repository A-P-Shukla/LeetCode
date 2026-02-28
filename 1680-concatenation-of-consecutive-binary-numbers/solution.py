class Solution:
    def concatenatedBinary(self, n: int) -> int:
        MOD = 10**9 + 7
        res = 0
        length = 0  # bit-length of the current number i

        for i in range(1, n + 1):
            # Bit length increases when i is a power of 2
            if (i & (i - 1)) == 0:
                length += 1

            # Shift existing result left by `length` bits and OR in i
            res = ((res << length) | i) % MOD

        return res

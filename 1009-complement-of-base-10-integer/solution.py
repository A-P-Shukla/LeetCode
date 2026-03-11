class Solution:
    def bitwiseComplement(self, n: int) -> int:
        # Edge case: complement of 0 is 1
        if n == 0:
            return 1

        # Build a mask of all 1s with the same bit-length as n
        # e.g. n=5 (101) -> mask=7 (111)
        mask = 1
        while mask < n:
            mask = (mask << 1) | 1

        # XOR flips all bits of n within its bit-length range
        return n ^ mask

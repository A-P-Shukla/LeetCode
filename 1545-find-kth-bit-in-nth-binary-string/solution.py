class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        # Base case: S1 = "0"
        if n == 1:
            return '0'

        # Length of Sn is 2^n - 1
        length = (1 << n) - 1
        mid = length // 2 + 1

        if k == mid:
            # The middle bit is always '1' for n > 1
            return '1'
        elif k < mid:
            # First half is identical to S_{n-1}
            return self.findKthBit(n - 1, k)
        else:
            # Second half is the reverse-inverted copy of S_{n-1}
            # Mirror position in S_{n-1}
            mirrored_bit = self.findKthBit(n - 1, length - k + 1)
            return '1' if mirrored_bit == '0' else '0'

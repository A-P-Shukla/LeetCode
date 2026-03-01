class Solution:
    def minPartitions(self, n: str) -> int:
        # The answer is simply the maximum digit in the string.
        # Each digit position requires at least max_digit deci-binary numbers
        # to contribute a 1 at that position enough times.
        return int(max(n))

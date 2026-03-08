class Solution:
    def findDifferentBinaryString(self, nums: list[str]) -> str:
        # Cantor's Diagonal Argument:
        # For each index i, flip the i-th character of the i-th string.
        # The result differs from every string in nums at position i.
        return ''.join(
            '1' if nums[i][i] == '0' else '0'
            for i in range(len(nums))
        )

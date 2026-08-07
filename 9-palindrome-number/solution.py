class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        og = x
        rn = 0

        while og > 0:
            rem = og % 10
            rn = rn * 10 + rem
            og //= 10

        return rn == x

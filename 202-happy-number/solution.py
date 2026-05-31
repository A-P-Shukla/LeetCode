class Solution:
    def isHappy(self, n: int) -> bool:
        def sum_of_squares(x: int) -> int:
            return sum(int(d) ** 2 for d in str(x))

        slow, fast = n, sum_of_squares(n)
        while fast != 1 and slow != fast:
            slow = sum_of_squares(slow)
            fast = sum_of_squares(sum_of_squares(fast))
        return fast == 1

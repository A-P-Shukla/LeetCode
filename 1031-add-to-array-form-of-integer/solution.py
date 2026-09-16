from typing import List


class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        n = len(num)
        carry = 0

        i = n - 1
        while i >= 0 and (k > 0 or carry > 0):
            total = num[i] + k % 10 + carry
            if total > 9:
                carry = total // 10
                num[i] = total % 10
            else:
                carry = 0
                num[i] = total
            k //= 10
            i -= 1

        while k > 0 or carry > 0:
            x = k % 10 + carry
            num.insert(0, x % 10)
            carry = x // 10
            k //= 10

        return num

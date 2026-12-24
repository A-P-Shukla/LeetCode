import math
from typing import List

class Solution:
    def bulbSwitch(self, n: int) -> int:
        """
        Return the count of bulbs that are on after n rounds.
        This equals the integer square root of n.
        """
        return math.isqrt(n)
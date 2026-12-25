class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        """
        Return the number of distinct bulb configurations after exactly `presses` button presses.
        The state of bulbs beyond the third is fully determined by the first three.
        """
        n = min(n, 3)
        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        # n >= 3
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
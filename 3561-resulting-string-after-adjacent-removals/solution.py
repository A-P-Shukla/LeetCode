class Solution:
    def removeAdjacent(self, s: str) -> str:
        """
        Simulate leftmost consecutive-pair removals using a stack.
        """
        stack: list[str] = []
        for c in s:
            if stack and self._consecutive(stack[-1], c):
                stack.pop()            # both characters disappear
            else:
                stack.append(c)
        return "".join(stack)

    @staticmethod
    def _consecutive(a: str, b: str) -> bool:
        """Return True if a and b are consecutive in circular alphabet."""
        diff = abs(ord(a) - ord(b))
        return diff == 1 or diff == 25   # 25 == |'a'-'z'|
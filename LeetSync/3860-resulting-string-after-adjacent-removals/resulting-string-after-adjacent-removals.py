class Solution:
    def resultingString(self, s: str) -> str:
        stack: list[str] = []
        for c in s:
            if stack and self._consecutive(stack[-1], c):
                stack.pop()
            else:
                stack.append(c)
        return "".join(stack)

    @staticmethod
    def _consecutive(a: str, b: str) -> bool:
        diff = abs(ord(a) - ord(b))
        return diff == 1 or diff == 25

class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        result = []
        count = [0]  # mutable counter for use inside nested function

        def backtrack(current: list[str]) -> bool:
            if len(current) == n:
                count[0] += 1
                if count[0] == k:
                    result.extend(current)
                    return True
                return False

            for ch in ('a', 'b', 'c'):
                # Happy string constraint: no two adjacent characters are the same
                if not current or current[-1] != ch:
                    current.append(ch)
                    if backtrack(current):
                        return True
                    current.pop()

            return False

        backtrack([])
        return ''.join(result)

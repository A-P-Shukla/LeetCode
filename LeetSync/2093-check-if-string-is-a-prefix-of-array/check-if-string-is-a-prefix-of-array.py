class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0

        for word in words:
            if i + len(word) > len(s):
                return False

            if s[i : i + len(word)] != word:
                return False

            i += len(word)

            if i == len(s):
                return True

        return False

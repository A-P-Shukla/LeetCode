class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(' ')

        if len(pattern) != len(words):
            return False

        word_to_char: dict[str, str] = {}
        used_chars: set[str] = set()

        for ch, word in zip(pattern, words):
            if word not in word_to_char and ch not in used_chars:
                word_to_char[word] = ch
                used_chars.add(ch)
            elif word_to_char.get(word) != ch:
                return False

        return True

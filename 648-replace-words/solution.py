class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        root_set = set(dictionary)

        def find_root(word: str) -> str:
            for l in range(1, len(word) + 1):
                root = word[:l]
                if root in root_set:
                    return root
            return word

        return " ".join(find_root(word) for word in sentence.split())

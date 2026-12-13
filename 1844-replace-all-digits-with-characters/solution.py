from typing import List

def shift(c: str, x: str) -> str:
    """
    Return the character obtained by shifting `c` forward by the integer value of `x`.
    Precondition: the resulting character does not exceed 'z'.
    """
    return chr(ord(c) + int(x))

class Solution:
    def replaceDigits(self, s: str) -> str:
        """
        Traverse odd indices, replace each digit with shift(s[i-1], s[i]).
        """
        s_list: List[str] = list(s)  # mutable sequence
        for i in range(1, len(s_list), 2):
            s_list[i] = shift(s_list[i - 1], s_list[i])
        return "".join(s_list)
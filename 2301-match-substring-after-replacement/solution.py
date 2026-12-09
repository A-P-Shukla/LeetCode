from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # Build mapping: old char -> set of possible new chars
        allow: dict[str, set[str]] = {}
        for old, new in mappings:
            allow.setdefault(old, set()).add(new)

        n, m = len(s), len(sub)
        if m > n:
            return False

        for start in range(n - m + 1):
            ok = True
            for i in range(m):
                sc = s[start + i]
                pc = sub[i]
                if sc == pc:
                    continue
                if pc not in allow or sc not in allow[pc]:
                    ok = False
                    break
            if ok:
                return True
        return False
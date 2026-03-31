class Solution:
    def generateString(self, str1: str, str2: str) -> str:
        n, m = len(str1), len(str2)
        N = n + m - 1
        res = ['?'] * N
        fixed = [False] * N

        # Step 1: Fix characters required by 'T' constraints
        for i in range(n):
            if str1[i] == 'T':
                for k in range(m):
                    if res[i + k] != '?' and res[i + k] != str2[k]:
                        return ""  # Conflict between two 'T' constraints
                    res[i + k] = str2[k]
                    fixed[i + k] = True

        # Step 2: Fill unassigned positions with 'a' (lexicographically smallest)
        for i in range(N):
            if res[i] == '?':
                res[i] = 'a'

        # Step 3: Fix 'F' violations greedily left to right
        for i in range(n):
            if str1[i] == 'F':
                if res[i:i + m] == list(str2):
                    resolved = False
                    # Change the rightmost non-fixed character in the window
                    for j in range(i + m - 1, i - 1, -1):
                        if fixed[j]:
                            continue
                        original = res[j]
                        for c in 'abcdefghijklmnopqrstuvwxyz':
                            if c == original or c == str2[j - i]:
                                continue
                            res[j] = c
                            # Verify no earlier 'F' constraint is now violated
                            valid = True
                            for kk in range(max(0, j - m + 1), i + 1):
                                if str1[kk] == 'F' and res[kk:kk + m] == list(str2):
                                    valid = False
                                    break
                            if valid:
                                resolved = True
                                break
                            res[j] = original  # backtrack
                        if resolved:
                            break
                    if not resolved:
                        return ""

        return ''.join(res)

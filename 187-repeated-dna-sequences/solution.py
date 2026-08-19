from typing import List


class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        ans = []
        mp: dict[str, int] = {}

        for i in range(len(s)):
            temp = s[i:i + 10]
            mp[temp] = mp.get(temp, 0) + 1
            if mp[temp] == 2:
                ans.append(temp)

        return ans

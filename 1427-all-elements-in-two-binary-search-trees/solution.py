from typing import List, Optional


class Solution:
    def getAllElements(self, root1: Optional['TreeNode'], root2: Optional['TreeNode']) -> List[int]:
        s1 = []
        s2 = []
        r1 = root1
        r2 = root2
        res = []

        while r1 is not None or r2 is not None or s1 or s2:
            while r1 is not None:
                s1.append(r1)
                r1 = r1.left

            while r2 is not None:
                s2.append(r2)
                r2 = r2.left

            if not s2 or (s1 and s1[-1].val <= s2[-1].val):
                temp = s1.pop()
                res.append(temp.val)
                r1 = temp.right
            else:
                temp = s2.pop()
                res.append(temp.val)
                r2 = temp.right

        return res

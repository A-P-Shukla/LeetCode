class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos = [x for x in nums if x > 0]
        neg = [x for x in nums if x < 0]
        ans = []
        for p, n in zip(pos, neg):
            ans.append(p)
            ans.append(n)
        return ans

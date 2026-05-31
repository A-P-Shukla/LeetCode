class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        cand1, cand2, cnt1, cnt2 = 0, 1, 0, 0

        for n in nums:
            if n == cand1:
                cnt1 += 1
            elif n == cand2:
                cnt2 += 1
            elif cnt1 == 0:
                cand1, cnt1 = n, 1
            elif cnt2 == 0:
                cand2, cnt2 = n, 1
            else:
                cnt1 -= 1
                cnt2 -= 1

        threshold = len(nums) // 3
        return [c for c in (cand1, cand2)
                if nums.count(c) > threshold]

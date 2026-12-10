class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {v: i for i, v in enumerate(nums)}

        for old, new in operations:
            idx = pos[old]          
            nums[idx] = new         
            del pos[old]            
            pos[new] = idx          

        return nums
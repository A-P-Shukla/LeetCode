from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # Build value -> index map
        pos = {v: i for i, v in enumerate(nums)}

        # Process each operation in O(1) time
        for old, new in operations:
            idx = pos[old]          # old is guaranteed to be present
            nums[idx] = new         # replace value in place
            del pos[old]            # remove old mapping
            pos[new] = idx          # insert new mapping

        return nums
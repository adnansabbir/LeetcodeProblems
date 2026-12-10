class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        num_idx_map = {num:i for i, num in enumerate(nums)}
        
        for p,c in operations:
            nums[num_idx_map[p]] = c
            num_idx_map[c] = num_idx_map[p]
            # del num_idx_map[p]
        
        return nums
            

        
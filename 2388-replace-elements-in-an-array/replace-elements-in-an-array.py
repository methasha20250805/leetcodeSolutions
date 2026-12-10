class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        num_to_idx = {num: i for i, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            idx = num_to_idx[old_val]
            nums[idx] = new_val
            num_to_idx[new_val] = idx
            del num_to_idx[old_val]
            
        return nums

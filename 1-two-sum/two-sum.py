class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        self = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in self:
                return [self[complement],i]
            self[num] =i
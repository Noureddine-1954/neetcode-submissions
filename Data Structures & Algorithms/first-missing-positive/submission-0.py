class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        pos = 1
        nums = set(nums)

        while pos in nums:
            pos += 1
        
        return pos
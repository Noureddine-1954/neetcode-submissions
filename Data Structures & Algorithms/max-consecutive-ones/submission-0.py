class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count = 0
        i = 0
        ln = len(nums)

        while i < ln:
            count = 0
            while i < ln and nums[i] == 1:
                i += 1
                count += 1
            if count > max_count:
                max_count = count
            i += 1

        return max_count
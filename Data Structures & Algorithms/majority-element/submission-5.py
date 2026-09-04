class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        lim = len(nums) / 2

        for n in nums:
            freq[n] = freq.get(n, 0) + 1
            if freq[n] >= lim:
                return n
        
        return nums[0]
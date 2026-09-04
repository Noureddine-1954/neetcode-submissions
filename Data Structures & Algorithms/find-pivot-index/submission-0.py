class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        i = 0
        least = 0
        total = sum(nums)

        for i in range(len(nums)):
            total -= nums[i]
            if least == total:
                return i
            least += nums[i]

        return -1
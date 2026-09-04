class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i, j = 0, len(nums)-1

        while i <= j:
            median = (i + j) // 2
            if target < nums[median]:
                j = median - 1
            elif target > nums[median]:
                i = median + 1
            else:
                return median

        return -1
def search(nums: List[int], target: int) -> int:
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

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        return search(list(chain.from_iterable(matrix)), target) != -1
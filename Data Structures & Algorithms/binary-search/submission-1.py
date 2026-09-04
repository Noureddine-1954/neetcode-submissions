def rec_search(nums, left, right, target):
    if left > right:
        return -1
    center = (left + right) // 2
    if nums[center] == target:
        return center
    if target > nums[center]:
        return rec_search(nums, center+1, right, target)
    elif target < nums[center]:
        return rec_search(nums, left, center-1, target)
    return center

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return rec_search(nums, 0, len(nums)-1, target)
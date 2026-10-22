class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, m, r = 0, len(nums)//2, len(nums)-1
        _min = m

        if len(nums) == 1:
            if nums[0] == target:
                return 0
            else:
                return -1

        if len(nums) == 2:
            if nums[0] == target:
                return 0
            elif nums[1] == target:
                return 1
            else:
                return -1

        if nums[0] <= nums[-1]:
            _min = 0
        else:
            while l <= r:
                if m < len(nums) - 1 and nums[m] > nums[m + 1]:
                    _min = m + 1
                    break
                if nums[l] > nums[m]:
                    r = m - 1
                else :
                    l = m + 1
                m = (l + r) // 2


        if nums[_min] == target : 
            return _min

        if _min == 0:
            l = 0
            r = len(nums)

        elif nums[_min] <= target <= nums[-1]:
            r = len(nums)
            l = _min

        else:
            r = _min - 1
            l = 0
        
        if target == nums[_min]:
            return _min

        while l <= r:
            m = (l + r) // 2
            if m >= len(nums) : 
                break
            if nums[m] == target:
                return m
            if nums[m] < target:
                l = m+1
            elif nums[m] > target:
                r = m-1

        return -1
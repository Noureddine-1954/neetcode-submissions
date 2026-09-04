class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nums1 = set(nums1)
        nums2 = set(nums2)
        ln1 = len(nums1)
        ln2 = len(nums2)
        result = []

        if ln1 < ln2:
            for n in nums2:
                if n in nums1:
                    result.append(n)
        else:
            for n in nums1:
                if n in nums2:
                    result.append(n)

        return result
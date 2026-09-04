class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lib = {}
        nb = 0
        if (len(nums) == 0):
            return 0
        for n in nums:
            if n not in lib:
                lib[n] = []
        for n in nums:
            nb = n
            while nb in nums:
                if nb not in lib[n]:
                    lib[n].append(nb)
                nb += 1
        max = len(lib[nums[0]])
        for n in lib.values():
            if max < len(n):
                max = len(n)
        return (max)
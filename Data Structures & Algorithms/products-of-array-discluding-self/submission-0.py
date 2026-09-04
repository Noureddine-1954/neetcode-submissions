class Solution:

    def product(lst):
        prod = 1
        for e in lst:
            prod *= e
        return prod

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        out = []
        for i in range(len(nums)):
            nb = nums[:]
            nb.pop(i)
            out.append(Solution.product(nb))
        return (out)
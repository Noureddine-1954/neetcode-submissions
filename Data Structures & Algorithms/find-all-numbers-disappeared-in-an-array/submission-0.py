class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        numeros = set(nums)
        dis = []
        for i in range(1, len(nums)+1):
            if i not in numeros:
                dis.append(i)
        return dis
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        count = 0
        content = []
        for n in nums:
            if n != val:
                content.append(n)
                count += 1
        nums[:] = content
        return count
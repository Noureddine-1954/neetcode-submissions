class Solution:
    def countElements(self, arr: List[int]) -> int:
        lookup = set(arr)
        count = 0
        
        for x in arr:
            if x + 1 in lookup:
                count += 1 

        return count
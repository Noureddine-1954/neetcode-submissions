class Solution:
    def countElements(self, arr: List[int]) -> int:
        arr = tuple(arr)
        count = 0
        i, lni = 0, len(arr)
        
        while i < lni:
            while i < lni and arr[i]+1 in arr:
                i += 1
                count += 1
            i += 1

        return count
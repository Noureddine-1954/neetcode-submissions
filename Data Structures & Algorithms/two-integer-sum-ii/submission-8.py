class Solution:
    def twoSum(self, s: List[int], target: int) -> List[int]:

        length = len(s)   
        i = 0
        j = length - 1

        while i < length and j > -1:

            if s[i] + s[j] == target:
                return [i+1, j+1]
                
            elif s[i] + s[j] < target:
                i += 1

            else:
                j -= 1
class Solution:
    def threeSum(self, s: List[int]) -> List[List[int]]:
        s.sort()
        result = []
        length = len(s)
        k = 0

        while k < length - 2:

            if k > 0 and s[k] == s[k-1]:
                k += 1
                continue
                
            target = -s[k]
            i = k + 1
            j = length - 1
            
            while i < j:
                if s[i] + s[j] == target:
                    result.append([s[k], s[i], s[j]])
                    i += 1
                    j -= 1
                    
                    while i < j and s[i] == s[i-1]:
                        i += 1
                        
                    while i < j and s[j] == s[j+1]:
                        j -= 1
                        
                elif s[i] + s[j] < target:
                    i += 1
                else:
                    j -= 1
            k += 1

        return result
class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        i = 0
        
        for char in s:
            if char in freq:
                freq[char][0] += 1
            else:
                freq[char] = [1, i]
            i += 1

        for e in freq:
            if freq[e][0] == 1:
                return freq[e][1]
        
        return -1
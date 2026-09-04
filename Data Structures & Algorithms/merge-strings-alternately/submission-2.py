class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s = ""
        i, j = 0, 0
        li, lj = len(word1), len(word2)

        while i < li and j < lj:
            s += word1[i]
            s += word2[j]
            i += 1
            j += 1
        
        while i < li:
            s += word1[i]
            i += 1

        while j < lj:
            s += word2[j]
            j += 1
        
        return s
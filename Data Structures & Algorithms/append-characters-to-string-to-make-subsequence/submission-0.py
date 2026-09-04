class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        i, j = 0, 0
        li, lj = len(s), len(t)
        count = 0

        while i < li:
            if j < lj and s[i] == t[j]:
                j += 1
            i += 1
        
        return lj - j

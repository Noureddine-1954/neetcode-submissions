class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s == s[::-1]:
            return True
        i = 0
        ln = len(s)
        deleted = ""

        while i+1 < ln:
            deleted = s[:i] + s[i+1:]
            if deleted == deleted[::-1]:
                return True
            i += 1
        
        return False
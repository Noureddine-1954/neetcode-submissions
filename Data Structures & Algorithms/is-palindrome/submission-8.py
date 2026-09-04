class Solution:
    def isPalindrome(self, s: str) -> bool:
        ln = len(s)
        j = ln - 1
        i = 0
        while i < j:
            while i < ln and not s[i].isalnum():
                i += 1
            while j > -1 and not s[j].isalnum():
                j -= 1
            if i < ln and j > -1 and s[i].lower() != s[j].lower():
                return False
            i += 1
            j -= 1
        return True
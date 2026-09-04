class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ransomNote = list(ransomNote)
        magazine = list(magazine)
        for c in ransomNote:
            if c not in magazine:
                return False
            else:
                magazine.remove(c)
        return True
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        array1 = [0] * 26
        array2 = [0] * 26
        for i in s:
            array1[ord(i) - ord('a')] += 1
        for j in t:
            array2[ord(j) - ord('a')] += 1
        for i in range(26):
            if (array1[i] != array2[i]):
                return False
        return True
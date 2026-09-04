class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        for string in permutations(s1):
            string = "".join(s for s in string)
            if string in s2:
                return True
        return False
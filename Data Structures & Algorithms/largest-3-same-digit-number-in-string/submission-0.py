class Solution:
    def largestGoodInteger(self, num: str) -> str:
        biggest = "-1"
        i = 0
        for c in num:
            if c * 3 in num and int(c * 3) > int(biggest):
                biggest = c * 3
        if biggest == "-1":
            return ""
        else:
            return biggest
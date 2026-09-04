class Solution:
    def reverseString(self, s: List[str]) -> None:
        i = 0
        lim = len(s)

        while i < lim/2:
            t = s[i]
            s[i] = s[lim-1-i]
            s[lim-1-i] = t
            i += 1
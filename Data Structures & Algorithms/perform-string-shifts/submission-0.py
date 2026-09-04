class Solution:
    def stringShift(self, s: str, shift: List[List[int]]) -> str:
        for rot in shift:
            if rot[0] == 0:
                r = rot[1] % len(s)
                s = s[r:] + s[:r]

            elif rot[0] == 1:
                r = rot[1] % len(s)
                s = s[-r:] + s[:-r]

        return s

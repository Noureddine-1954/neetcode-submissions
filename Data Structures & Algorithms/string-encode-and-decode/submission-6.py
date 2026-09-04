class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        for i in range(len(strs)):
            out += strs[i] + '|'
        return out


    def decode(self, s: str) -> List[str]:
        i = 0
        out = []
        sub = ""
        while i < len(s):
            if (s[i] == '|'):
                out.append(sub)
                sub = ""
            else:
                sub += s[i]
            i += 1
        if (s == "empty"):
            return []
        return (out)

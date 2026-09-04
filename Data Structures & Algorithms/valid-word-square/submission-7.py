class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        i, j = 0, 0
        li, lj = len(words), len(words[0])

        while i < len(words):
            j = 0
            while j < len(words[i]):
                if j >= len(words):
                    return False
                if i >= len(words[j]):
                    return False
                if words[i][j] != words[j][i]:
                    return False
                j += 1
            i += 1
        
        return True
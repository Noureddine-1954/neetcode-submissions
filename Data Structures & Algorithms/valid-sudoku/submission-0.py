def has_dup(lst):
    seen = set()
    for x in lst:
        if x == '.':
            continue
        elif x in seen:
            return True
        seen.add(x)
    return False

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if has_dup(board[i]):
                return False
        for j in range(9):
            col = []
            for i in range(9):
                col.append(board[i][j])  
            if has_dup(col):
                return False
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                block = [row[c:c+3] for row in board[r:r+3]]
                if has_dup(block[0] + block[1] + block[2]):
                    return False
        return True
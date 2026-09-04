def rev(n):
    if n == '6':
        return '9'
    elif n == '9':
        return '6'
    else:
        return n

class Solution:
    def confusingNumber(self, n: int) -> bool:
        n = str(n)
        number = ""
        not_allowed = ['2', '3', '4', '5', '7']
        for nb in n:
            if nb in not_allowed:
                return False
            else:
                number += rev(nb)
        
        return number[::-1] != n
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        try:
            for c in s:
                if c == '(':
                    stack.append(c)
                elif c == '[':
                    stack.append(c)
                elif c == '{':
                    stack.append(c)
                elif c == ')':
                    if stack.pop() != '(':
                        raise Exception
                elif c == ']':
                    if stack.pop() != '[':
                        raise Exception
                elif c == '}':
                    if stack.pop() != '{':
                        raise Exception
        except Exception:
            return False
        
        if len(stack):
            return False
        
        return True
class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        wStack = []

        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            elif char == '*':
                wStack.append(i)
            else:
                if stack:
                    stack.pop()
                elif wStack:
                    wStack.pop()
                else:
                    return False
        

        while stack and wStack:
            if wStack.pop() < stack.pop():
                return False
        
        return len(stack) == 0
from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:
        validPairings = {'(' : ')', '{' : '}', '[' : ']'}
        stack = deque([])

        for char in s:
            if char in validPairings.keys():
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False
                openPair = stack.pop()
                if char != validPairings[openPair]:
                    return False
        
        if len(stack) > 0:
            return False
            
        return True
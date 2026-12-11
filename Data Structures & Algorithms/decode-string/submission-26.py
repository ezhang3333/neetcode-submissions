class Solution:
    def decodeString(self, s: str) -> str:
        if s is None or len(s) == 0:
            return ""  
        stack = []
        idx = 0

        while idx < len(s):
            if s[idx] != "]":
                stack.append(s[idx])
                idx += 1
                continue

            inner = ""
            while stack[-1] != "[":
                inner = stack.pop() + inner
            #remove "["
            stack.pop()
            
            multiplier = ""
            while stack and stack[-1].isdigit():
                multiplier = stack.pop() + multiplier

            stack.append(inner * int(multiplier))

            idx += 1
        
        return "".join(stack)

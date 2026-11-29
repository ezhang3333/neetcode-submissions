class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if not tokens:
            return 0

        stack = []
        operators = set(["+", '-', "/", "*"])

        for item in tokens:
            if item not in operators:
                stack.append(item)
            else:
                b = int(stack.pop())
                a = int(stack.pop())    

                match item:
                    case "+":
                        c = a + b
                    case "-":
                        c = a - b
                    case "/":
                        c = int(a / b)                        
                    case "*":
                        c = a * b

                stack.append(c)
        
        return int(stack[0])
                
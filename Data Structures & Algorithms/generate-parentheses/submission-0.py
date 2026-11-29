class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # definitely need a stack here
        # so with any "(" you must choose to either add it or exclude it
        # with ")" you must first verify that 

        result = []
        permutation = []
        stack = []

        # but do we also have to track how many available like opena nd clseod parenthesis we have left?

        def backtrack(openCount, closeCount):
            if len(permutation) == 2 * n:
                result.append("".join(permutation))
                return
            
            if openCount < n:
                # can add (
                permutation.append("(")
                backtrack(openCount + 1, closeCount)
                permutation.pop()


            if openCount > closeCount:
                permutation.append(")")
                backtrack(openCount, closeCount + 1)
                permutation.pop()
            
        backtrack(0, 0)
        return result

            

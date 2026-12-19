class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        results = []
        iteration = []

        def dfs(i):
            if len(iteration) == k:
                results.append(iteration.copy())
                return
    
            for j in range(i, n + 1):
                iteration.append(j)
                dfs(j + 1)
                iteration.pop()

        dfs(1)
        return results
class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        LEN = len(nums)

        def gcd(a, b):
            if b == 0:
                return abs(a)

            return gcd(b, a % b)

        visited = set()
        def dfs(node):
            visited.add(node)

            for j in range(LEN):
                if node == j or j in visited:
                    continue
                
                if gcd(nums[node], nums[j]) > 1:
                    dfs(j)

        dfs(0)
        return LEN == len(visited)

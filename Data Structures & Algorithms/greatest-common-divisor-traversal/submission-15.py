class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return True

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

        dfs(1)
        return LEN == len(visited)

class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        LEN = len(nums)

        def gcd(a, b):
            if b == 0:
                return abs(a)

            return gcd(b, a % b)

        adjList = defaultdict(list)

        for i in range(LEN):
            for j in range(i + 1, LEN):
                if gcd(nums[i], nums[j]) > 1:
                    adjList[i].append(j)
                    adjList[j].append(i)

        visited = set()
        def dfs(node):
            visited.add(node)

            for neighbor in adjList[node]:
                if neighbor not in visited:
                    dfs(neighbor)

        dfs(0)
        return LEN == len(visited)

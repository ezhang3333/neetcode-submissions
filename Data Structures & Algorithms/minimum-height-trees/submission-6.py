class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        distance = [[-1] * n for _ in range(n)]
        adjList = defaultdict(list)

        for a,b in edges:
            adjList[b].append(a)
            adjList[a].append(b)

        def dfs(root, node, dist):
            distance[root][node] = dist

            for neighbor in adjList[node]:
                if distance[root][neighbor] == -1:
                        dfs(root, neighbor, dist + 1)
        
        for i in range(n):
            dfs(i, i, 0)

        heights = [max(row) for row in distance]
        minHeight = min(heights)

        return [i for i in range(n) if heights[i] == minHeight]
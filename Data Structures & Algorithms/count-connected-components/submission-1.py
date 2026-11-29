class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        numComponents = 0
        visited = [-1] * n

        graph = {}

        for a,b in edges:
            if a not in graph:
                graph[a] = [b]
            else:
                graph[a].append(b)
            
            if b not in graph:
                graph[b] = [a]
            else:
                graph[b].append(a)
            
        for i in range(n):
            if visited[i] != -1:
                continue

            queue = [i]

            while queue:
                node = queue.pop()
                if visited[node] != -1:
                    continue

                if node in graph:
                    for neighbor in graph[node]:
                        queue.append(neighbor)
                        visited[node] = 1

            numComponents += 1

        return numComponents

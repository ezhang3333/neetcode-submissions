class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # valid tree is a graph with no cycle
        adjList = {}
        for a, b in edges:
            if a not in adjList:
                adjList[a] = [b]
            else:
                adjList[a].append(b)
            
            if b not in adjList:
                adjList[b] = [a]
            else:
                adjList[b].append(a)

        visited = set()

        def hasCycle(node, parent) -> bool:
            visited.add(node)
            
            if node in adjList:
                for neighbor in adjList[node]:
                    if neighbor == parent:
                        continue

                    if neighbor in visited:
                        return True

                    if hasCycle(neighbor, node):
                        return True
            return False

        
        if hasCycle(0, -1):
            return False
        
        return len(visited) == n
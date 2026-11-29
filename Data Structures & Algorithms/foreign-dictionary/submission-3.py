class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adjList = {}
        inDegrees = {}
        for word in words:
            for c in word:
                if c not in adjList:
                    adjList[c] = set()
                    inDegrees[c] = 0


        for i in range(len(words) - 1):
            first, second = words[i], words[i + 1]
            idx = 0

            while idx < len(first) and idx < len(second) and first[idx] == second[idx]:
                idx += 1
            
            if idx == len(first):
                continue
            if idx == len(second):
                return ""

            if second[idx] not in adjList[first[idx]]:
                adjList[first[idx]].add(second[idx])
                inDegrees[second[idx]] += 1
        
        queue = []
        visited = []
        for char in adjList:
            if inDegrees[char] == 0:
                queue.append(char)
        
        while queue:
            node = queue.pop()
            visited.append(node)

            if node in adjList:
                for neighbor in adjList[node]:
                    if inDegrees[neighbor] == 1:
                        queue.append(neighbor)
                    
                    inDegrees[neighbor] -= 1
        
        return "".join(visited) if len(visited) == len(adjList) else ""
            
        
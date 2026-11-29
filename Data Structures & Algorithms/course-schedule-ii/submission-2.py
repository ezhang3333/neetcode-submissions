class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereqs = {}
        for a, b in prerequisites:
            if a in prereqs:
                prereqs[a].append(b)
            else:
                prereqs[a] = [b]
        
        visiting = set()
        visited = set()
        result = []
        
        def noCycle(node) -> bool:
            if node in visiting:
                return False

            if node in visited:
                return True
            
            visiting.add(node)
            if node in prereqs:
                for neighbor in prereqs[node]:
                    res = noCycle(neighbor)

                    if not res:
                        return False

            visiting.remove(node)
            visited.add(node)
            result.append(node)
            return True

        for i in range(numCourses):
            if not noCycle(i):
                return []

        
        return result
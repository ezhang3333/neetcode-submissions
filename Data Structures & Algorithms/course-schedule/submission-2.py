class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq = {}

        for a, b in prerequisites:
            if a in prereq:
                prereq[a].append(b)
            else:
                prereq[a] = [b]


        visiting = set()
        visited = set()

        def dfs(node) -> bool:
            if node in visiting:
                return False
            
            if node in visited:
                return True

            visiting.add(node)
            if node in prereq:
                for neighbor in prereq[node]:
                    if not dfs(neighbor):
                        return False
            
            visiting.remove(node)
            visited.add(node)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True            
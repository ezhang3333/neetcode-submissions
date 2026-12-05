class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        inDegrees = [0] * (n + 1)
        adjList = {}

        # town judge exists if in degrees of node is 3 and it has no edges outgiong
        # make sure to detect if multiple judges exist

        for a, b in trust:
            inDegrees[b] += 1
            if a not in adjList:
                adjList[a] = set([b])
            else:
                adjList[a].add(b)
        
        judge = -1
        for i in range(1, n + 1):
            if inDegrees[i] == n - 1 and i not in adjList:
                if judge == -1:
                    judge = i
                else:
                    return -1
        
        return judge
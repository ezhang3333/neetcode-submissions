class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        inDegrees = [0] * (n + 1)
        adjList = defaultdict(set)

        # town judge exists if in degrees of node is 3 and it has no edges outgiong
        # make sure to detect if multiple judges exist

        for a, b in trust:
            inDegrees[b] += 1
            adjList[a].add(b)
        
        judge = -1
        count = 0
        for i in range(1, n + 1):
            if inDegrees[i] == n - 1 and i not in adjList:
                judge = i
                count += 1
        
        return judge if count == 1 else -1
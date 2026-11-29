from collections import defaultdict

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adjList = {i: [] for i in range(len(points))}

        for i in range(len(points)):
            x1, y1 = points[i][0], points[i][1]

            for j in range(i + 1, len(points)):
                x2, y2 = points[j][0], points[j][1]
                cost = abs(x1 - x2) + abs(y1 - y2)

                adjList[i].append((cost, j))
                adjList[j].append((cost, i))
    
        totalCost = 0
        visited = set()
        minHeap = [(0, 0)]
        while minHeap:
            cost, point = heapq.heappop(minHeap)
            if point in visited:
                continue

            visited.add(point)
            totalCost += cost

            for neighborCost, neighbor in adjList[point]:
                heapq.heappush(minHeap, (neighborCost, neighbor))

        return totalCost
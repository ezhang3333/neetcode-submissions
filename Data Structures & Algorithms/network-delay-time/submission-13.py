class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        if n == 1:
            return 0

        adjList = {}
        for source, target, cost in times:
            if source in adjList:
                adjList[source].append((target, cost))
            else:
                adjList[source] = [(target, cost)]

        if k not in adjList:
            return -1

        cost = [2**31 - 1] * n
        cost[k - 1] = 0
        minHeap = [(0, k)]

        while minHeap:
            base, source = heapq.heappop(minHeap)

            if source in adjList:
                for neighbor, dist in adjList[source]:
                    if base + dist < cost[neighbor - 1]:
                        cost[neighbor - 1] = base + dist
                        heapq.heappush(minHeap, (cost[neighbor - 1], neighbor))
        print(minHeap)
        print(cost)
        maxTime = -1
        for idx in range(n):
            if idx == k - 1:
                continue
            
            if cost[idx] == 2**31 - 1:
                return -1
            else:
                maxTime = max(maxTime, cost[idx])

        return maxTime

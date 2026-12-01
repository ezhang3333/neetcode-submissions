class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adjList = {}
        for u, v, w in edges:
            if u not in adjList:
                adjList[u] = [(v, w)]
            else:
                adjList[u].append((v, w))
        
        dist = {}
        for i in range(n):
            if i == src:
                dist[i] = 0
            else:
                dist[i] = 2**32 - 1

        minHeap = [(src, dist[src])]

        while minHeap:
            curr, currDist = heapq.heappop(minHeap)

            if curr in adjList:
                for neighbor, weight in adjList[curr]:
                    if dist[neighbor] > currDist + weight:
                        heapq.heappush(minHeap, (neighbor, currDist + weight))
                        dist[neighbor] = currDist + weight

        for key in dist:
            if dist[key] == 2**32 - 1:
                dist[key] = -1
        return dist
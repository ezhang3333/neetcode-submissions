import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # need a min heap of closest values to (0, 0)
        heap = []

        for point in points:
            dist = math.sqrt(point[0] ** 2 + point[1] ** 2)

            heapq.heappush(heap, (-dist, point))

            while len(heap) > k:
                heapq.heappop(heap)
        
        return [point for dist, point in heap]
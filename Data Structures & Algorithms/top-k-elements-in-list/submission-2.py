from collections import defaultdict
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numberToFreq = defaultdict(int)

        for val in nums:
            numberToFreq[val] += 1
        
        heap = []
        for num, count in numberToFreq.items():
            heapq.heappush(heap, (count, num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
            
        return res
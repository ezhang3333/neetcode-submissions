class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        minHeap = []
        res = []

        for num in nums:
            heapq.heappush(minHeap, num)
        
        while minHeap:
            res.append(heapq.heappop(minHeap))
        
        return res
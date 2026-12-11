import heapq

class MedianFinder:

    def __init__(self):
        # bottom half of the values
        self.maxHeap = []
        # top half of the values
        self.minHeap = []

    def addNum(self, num: int) -> None:
        if len(self.maxHeap) == 0:
            self.maxHeap.append(-1 * num)
            return
        
        if len(self.minHeap) == 0:
            heapq.heappush(self.maxHeap, -1 * num)
            heapq.heappush(self.minHeap, -1 * heapq.heappop(self.maxHeap))
            return

        # both have values
        midLeft = -1 * self.maxHeap[0]
        midRight = self.minHeap[0]

        if midLeft <= num <= midRight:
            if len(self.maxHeap) > len(self.minHeap):
                heapq.heappush(self.minHeap, num)
            else:
                heapq.heappush(self.maxHeap, -1 * num)
        elif num < midLeft:
            heapq.heappush(self.maxHeap, -1 * num)
            if len(self.maxHeap) > len(self.minHeap) + 1:
                heapq.heappush(self.minHeap, -1 * heapq.heappop(self.maxHeap))
        else:
            heapq.heappush(self.minHeap, num)
            if len(self.minHeap) > len(self.maxHeap):
                heapq.heappush(self.maxHeap, -1 * heapq.heappop(self.minHeap))


    def findMedian(self) -> float:
        if (len(self.maxHeap) + len(self.minHeap)) % 2 == 0:
            return (-1 * self.maxHeap[0] + self.minHeap[0]) / 2
        else:
            return -1 * self.maxHeap[0]
        
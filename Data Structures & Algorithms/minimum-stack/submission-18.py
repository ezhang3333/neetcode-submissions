import heapq

# if we use a minHeap, that means on push and pop, we have to another heap insert and remove which is log(n)
# the alternative is to determine the minimum just inside getMin. That would be o(n)

class MinStack:

    def __init__(self):
        self.minHeap = []
        self.deleted= {}

        self.stack = []        

    def push(self, val: int) -> None:
        self.stack.append(val)
        heapq.heappush(self.minHeap, val)

    def pop(self) -> None:
        popVal = self.stack.pop()
        if self.minHeap[0] == popVal:
            heapq.heappop(self.minHeap)
        else:
            if popVal in self.deleted:
                self.deleted[popVal] += 1
            else:
                self.deleted[popVal] = 1

    def top(self) -> int:
            return self.stack[-1]

    def getMin(self) -> int:
        curr = self.minHeap[0]
        while curr in self.deleted and self.deleted[curr] >= 1:
            heapq.heappop(self.minHeap)
            self.deleted[curr] -= 1
            curr = self.minHeap[0]

        return self.minHeap[0] if self.minHeap else None

import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        for task in tasks:
            count[task] = count.get(task, 0) + 1

        maxHeap = [-freq for freq in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        queue = deque()

        while maxHeap or queue:
            time +=1
                
            if queue and queue[0][1] <= time:
                frequency, availableTime = queue.popleft()
                heapq.heappush(maxHeap, frequency)

            if maxHeap:
                freq = heapq.heappop(maxHeap)
                freq += 1

                if freq < 0:
                    queue.append((freq, time + n + 1))


        return time
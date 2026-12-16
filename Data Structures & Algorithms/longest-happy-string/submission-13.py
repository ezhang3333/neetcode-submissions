class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        maxHeap = [(-val, char) for val, char in [(a, "a"), (b, "b"), (c, "c")] if val > 0]
        heapq.heapify(maxHeap)

        happyStr = ""

        for i in range(a + b + c):
            if i > 1:
                mostCount, mostChar = heapq.heappop(maxHeap)
                if happyStr[-1] == happyStr[-2] and happyStr[-1] == mostChar:
                    if not maxHeap:
                        break
                    secondMost, secondChar = heapq.heappop(maxHeap)
                    happyStr = happyStr + secondChar
                    secondMost += 1
                    if secondMost < 0:
                        heapq.heappush(maxHeap, (secondMost, secondChar))
                else:
                    happyStr = happyStr + mostChar
                    mostCount += 1
                if mostCount < 0:
                    heapq.heappush(maxHeap, (mostCount, mostChar))
            else:
                mostCount, mostChar = heapq.heappop(maxHeap)
                happyStr = happyStr + mostChar
                mostCount += 1
                if mostCount < 0:
                    heapq.heappush(maxHeap,(mostCount, mostChar))
    
        return happyStr
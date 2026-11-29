import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0

        stones = [-stone for stone in stones]    
        heapq.heapify(stones)

        while len(stones) > 1:
            x = heapq.heappop(stones)
            y = heapq.heappop(stones)

            if x != y:
                newStone = -abs(x - y)
                heapq.heappush(stones, newStone)

        return -stones[0] if stones else 0
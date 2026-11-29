class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        dist = [2**32 - 1] * n
        dist[src] = 0

        for i in range(k + 1):
            temp = dist.copy()
            for start, end, price in flights:
                if dist[start] + price < temp[end]:
                    temp[end] = dist[start] + price 
            dist = temp
        
        print(dist)
        return dist[dst] if dist[dst] != 2**32 - 1 else -1
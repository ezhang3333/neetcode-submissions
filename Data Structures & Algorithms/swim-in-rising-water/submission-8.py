class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        visited = set()
        maxHeight = 0
        minHeap = [(grid[0][0], 0, 0)]
        neighbors = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        while minHeap:
            val, row, col = heapq.heappop(minHeap)

            if (row, col) in visited:
                continue

            visited.add((row, col))
            maxHeight = max(maxHeight, val)
            
            if row == ROW - 1 and col == ROW - 1:
                return maxHeight
            
            for dx, dy in neighbors:
                x, y = row + dx, col + dy

                if 0 <= x < ROW and 0 <= y < COL and (x, y) not in visited:
                    heapq.heappush(minHeap, (grid[x][y], x, y))
        
        return grid[-1][-1]

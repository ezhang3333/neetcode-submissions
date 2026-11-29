from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pacificReachable = set()
        atlanticReachable = set()

        pacificQueue = deque()
        atlanticQueue = deque()

        for i in range(rows):
            pacificQueue.append((i, 0))
            atlanticQueue.append((i, cols - 1))

            pacificReachable.add((i, 0))
            atlanticReachable.add((i, cols - 1))

        for j in range(cols):
            pacificQueue.append((0, j))
            atlanticQueue.append((rows - 1, j))

            pacificReachable.add((0, j))
            atlanticReachable.add((rows - 1, j))

        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        while pacificQueue or atlanticQueue:
            if pacificQueue:
                x, y = pacificQueue.pop()

                for (dx, dy) in directions:
                    newRow, newCol = x + dx, y + dy

                    if (0 <= newRow < rows and
                        0 <= newCol < cols and
                        (newRow, newCol) not in pacificReachable and
                        heights[newRow][newCol] >= heights[x][y]):
                        pacificReachable.add((newRow, newCol))
                        pacificQueue.append((newRow, newCol))


            if atlanticQueue:
                x2, y2 = atlanticQueue.pop()

                for (dx2, dy2) in directions:
                    newRow2, newCol2 = x2 + dx2, y2 + dy2

                    if (0 <= newRow2 < rows and
                        0 <= newCol2 < cols and
                        (newRow2, newCol2) not in atlanticReachable and
                        heights[newRow2][newCol2] >= heights[x2][y2]):
                        atlanticReachable.add((newRow2, newCol2))
                        atlanticQueue.append((newRow2, newCol2))
        
        result = []
        for (rowIdx, colIdx) in pacificReachable:
            if (rowIdx, colIdx) in atlanticReachable:
                result.append((rowIdx, colIdx))

        print(pacificReachable)
        print(atlanticReachable)

        return result




from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])
        queue = deque()

        for i in range(rows):
            if board[i][0] == "O":
                queue.append((i, 0))
                board[i][0] = "S"
            
            if board[i][cols - 1] == "O":
                queue.append((i, cols - 1))
                board[i][cols - 1] = "S"


        for j in range(cols):
            if board[0][j] == "O":
                queue.append((0, j))
                board[0][j] = "S"

            if board[rows - 1][j] == "O":
                queue.append((rows - 1, j))
                board[rows - 1][j] = "S"
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while queue:
            x, y = queue.popleft()

            for (dx, dy) in directions:
                newX, newY = x + dx, y + dy

                if (0 <= newX < rows and
                    0 <= newY < cols and
                    board[newX][newY] == "O"):
                    board[newX][newY] = "S"
                    queue.append((newX, newY))

        for m in range(rows):
            for n in range(cols):
                if board[m][n] == "S":
                    board[m][n] = "O"
                elif board[m][n] == "O":
                    board[m][n] = "X"
                

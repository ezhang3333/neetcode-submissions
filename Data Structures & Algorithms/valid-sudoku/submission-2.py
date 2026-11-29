def isValidNine(nums: List[str]):
    seen = set()
    for strVal in nums:
        if strVal == ".":
            continue
        else:
            val = int(strVal)
            if val in seen:
                return False
            else:
                seen.add(val)
    return True 

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        subGridOrigins = [(0, 0), (0, 3), (0, 6), (3, 0), (3, 3), (3, 6), (6, 0), (6, 3), (6, 6)]
        boardLen = len(board)

        for i in range(boardLen):
            if isValidNine(board[i]) == False:
                return False
            col = []
            for j in range(boardLen):
                col.append(board[j][i])
                
            if isValidNine(col) == False:
                return False

        for x, y in subGridOrigins:
            subGrid = []
            for i in range(3):
                for j in range(3):
                    subGrid.append(board[x + i][y + j])
            if isValidNine(subGrid) == False:
                print(subGrid)
                return False
        
        return True

        
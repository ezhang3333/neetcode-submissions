"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        if grid is None:
            return None
        
        def dfs(indices):
            leftCol, rightCol, topRow, botRow = indices

            if leftCol == rightCol and topRow == botRow:
                return Node(grid[topRow][leftCol], True)

            seenZero = False
            seenOne = False
            for i in range(topRow, botRow + 1):
                for j in range(leftCol, rightCol + 1):
                    if seenZero and seenOne:
                        break
                    
                    if not seenZero and grid[i][j] == 0:
                        seenZero = True
                    if not seenOne and grid[i][j] == 1:
                        seenOne = True
                
                if seenZero and seenOne:
                    break
            
            if seenZero and not seenOne:
                return Node(0, True)
            elif seenOne and not seenZero:
                return Node(1, True)
            else:
                colMid = (leftCol + rightCol) // 2
                rowMid = (topRow + botRow) // 2

                node = Node(1, False)

                node.topLeft = dfs((leftCol, colMid, topRow, rowMid))
                node.topRight = dfs((colMid + 1, rightCol, topRow, rowMid))
                node.bottomLeft = dfs((leftCol, colMid, rowMid + 1, botRow))
                node.bottomRight = dfs((colMid + 1, rightCol, rowMid + 1, botRow))
                return node
        return dfs((0, len(grid) - 1, 0, len(grid) - 1))
                
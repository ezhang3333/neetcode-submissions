"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        start = Node(node.val)

        oldNodeToNew = {}
        oldNodeToNew[node] = start

        oldStack = [node]

        while oldStack:
            # pop from stack
            oldCurr = oldStack.pop()

            for oldNeighbor in oldCurr.neighbors:
                if oldNeighbor not in oldNodeToNew:
                    oldStack.append(oldNeighbor)
                    oldNodeToNew[oldNeighbor] = Node(oldNeighbor.val)

                oldNodeToNew[oldCurr].neighbors.append(oldNodeToNew[oldNeighbor])                

        return start            
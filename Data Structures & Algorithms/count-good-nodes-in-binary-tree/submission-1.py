# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxSoFar):
            if not node:
                return 0
            
            if node.val >= maxSoFar:
                good = 1
            else:
                good = 0
            
            maxSoFar = max(maxSoFar, node.val)

            return good + dfs(node.left, maxSoFar) + dfs(node.right, maxSoFar)

        return dfs(root, root.val)
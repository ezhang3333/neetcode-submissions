# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return 0, True
        
            leftDepth, leftBalanced = dfs(node.left)
            rightDepth, rightBalanced = dfs(node.right)

            height = 1 + max(leftDepth, rightDepth)
            balanced = (leftBalanced and rightBalanced and abs(leftDepth - rightDepth) <= 1)

            return height, balanced
        
        weDontCare, result = dfs(root)

        return result


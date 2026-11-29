# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def depthDfs(node) -> int:
            if not node:
                return 0
        
            left = depthDfs(node.left)
            right = depthDfs(node.right)

            return 1 + max(left, right)
        
        if not root:
            return True
        
        isLeftBalanced = self.isBalanced(root.left)
        isRightBalanced = self.isBalanced(root.right)

        leftDepth = depthDfs(root.left)
        rightDepth = depthDfs(root.right)

        return isLeftBalanced and isRightBalanced and abs(leftDepth - rightDepth) <= 1


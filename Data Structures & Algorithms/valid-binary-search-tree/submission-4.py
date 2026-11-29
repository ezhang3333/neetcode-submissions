# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, minimum, maximum):
            if not node:
                return True

            if node.val <= minimum or node.val >= maximum:
                return False
            
            return dfs(node.left, minimum, node.val) and dfs(node.right, node.val, maximum)
        
        return dfs(root, float("-inf"), float("inf"))

## Runtime : O(N) you have to go through every node in the tree worst case
## Space complexity : O(H) where H is worst case N but on a balanced tree its log abse 2 of N
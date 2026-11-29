# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root:
            return None
        
        def isAncestor(node, child):
            if not node:
                return False
            
            if node.val == child.val:
                return True
            
            return isAncestor(node.right, child) or isAncestor(node.left, child)
        
        if isAncestor(root.left, p) and isAncestor(root.left, q):
            return self.lowestCommonAncestor(root.left, p, q)

        if isAncestor(root.right, p) and isAncestor(root.right, q):
            return self.lowestCommonAncestor(root.right, p, q)

        return root
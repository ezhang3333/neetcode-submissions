# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        kCount = 0
        answer = None

        def dfs(node):
            nonlocal kCount, answer

            if not node or answer is not None:
                return
            
            dfs(node.left)

            kCount += 1
            if kCount == k:
                answer = node.val
                return
            
            dfs(node.right)
            return
        
        dfs(root)
        return answer
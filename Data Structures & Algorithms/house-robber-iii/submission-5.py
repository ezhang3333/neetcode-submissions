# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        cache = {}

        def dp(node, robbedParent):
            if node is None:
                return 0

            if (node, robbedParent) in cache:
                return cache[(node, robbedParent)]

            if robbedParent:
                cache[(node, robbedParent)] = dp(node.left, False) + dp(node.right, False)
            else:
                cache[(node, robbedParent)] = max(
                    node.val + dp(node.left, True) + dp(node.right, True),
                    dp(node.left, False) + dp(node.right, False)
                )

            return cache[(node, robbedParent)]

        return dp(root, False)
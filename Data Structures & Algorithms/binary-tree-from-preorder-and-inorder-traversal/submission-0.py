# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inOrderMap = {}
        for i, nodeVal in enumerate(inorder):
            inOrderMap[nodeVal] = i

        def dfs(index, left, right):
            if left > right:
                return None

            inIdx = inOrderMap[preorder[index]]
            currNode = TreeNode(preorder[index])

            leftSize = inIdx - left

            currNode.left = dfs(index + 1, left, inIdx - 1)
            currNode.right = dfs(index + 1 + leftSize, inIdx + 1, right)

            return currNode
        
        return dfs(0, 0, len(preorder) - 1)

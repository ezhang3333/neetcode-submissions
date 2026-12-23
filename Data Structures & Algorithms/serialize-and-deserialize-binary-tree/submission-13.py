# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    # for 0-indexed tree: left child in array is 2n + 1 and rght child is 2n + 2
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root is None:
            return ""
        queue = deque([root])
        values = []

        while queue:
            node = queue.popleft()
            if node is None:
                values.append("N")
                continue

            values.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)

        return ",".join(values) 

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "":
            return None

        treeArr = data.split(",")
        root = TreeNode(int(treeArr[0]))
        queue = deque([root])
        i = 1

        while queue:
            node = queue.popleft()

            if treeArr[i] != "N":
                node.left = TreeNode(int(treeArr[i]))
                queue.append(node.left)
            i += 1

            if treeArr[i] != "N":
                node.right = TreeNode(int(treeArr[i]))
                queue.append(node.right)
            i +=1

        return root


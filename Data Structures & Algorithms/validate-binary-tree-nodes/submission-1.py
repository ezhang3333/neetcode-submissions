class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.components = n
    
    def union(self, a, b):
        aParent = self.find(a)
        bParent = self.find(b)

        if aParent == bParent or bParent != b:
            return False
        
        self.components -= 1
        self.parent[b] = a
        return True
    
    def find(self, node):
        if self.parent[node] == node:
            return node
        
        self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: List[int], rightChild: List[int]) -> bool:
        dsu = DSU(n)

        for i in range(n):
            for neighbor in [leftChild[i], rightChild[i]]:
                if neighbor == -1:
                    continue
                if not dsu.union(i, neighbor):
                    return False
        
        return dsu.components == 1

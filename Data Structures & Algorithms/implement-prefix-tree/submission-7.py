class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
 
    def insert(self, word: str) -> None:
        level = self.root
        for c in word:
            if c not in level.children:
                level.children[c] = TrieNode()

            if c == word[-1] and not level.children[c].isEnd:
                level.children[c].isEnd = True            
            
            level = level.children[c]

    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c not in curr.children:
                return False
            
            curr = curr.children[c]
        
        return curr.isEnd
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c not in curr.children:
                return False
            
            curr = curr.children[c]
        
        return True
        
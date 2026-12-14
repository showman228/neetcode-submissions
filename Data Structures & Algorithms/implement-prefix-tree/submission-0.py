class TrieNode:
    def __init__(self) -> None:
        self.children: dict = {}
        self.isEnd: bool = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
        
            if char not in node.children:
                child = TrieNode()
                node.children[char] = child
            node = node.children[char]
        node.isEnd = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.isEnd        

    def startsWith(self, prefix: str) -> bool:
        
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
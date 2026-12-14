class TrieNode:
    def __init__(self) -> None:
        self.children: dict = {}
        self.isEnd: bool = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                child = TrieNode()
                node.children[char] = child
            node = node.children[char]
        node.isEnd = True

    def search(self, word: str) -> bool:
        
        def dfs(i: int, node: TrieNode):
            if i == len(word):
                return node.isEnd
            
            char = word[i]

            if char == ".":
                for child in node.children.values():
                    if dfs(i + 1, child):
                        return True
                return False
            else:
                if char not in node.children:
                    return False
                else:
                    return dfs(i + 1, node.children[char])

        
        return dfs(0, self.root)
            


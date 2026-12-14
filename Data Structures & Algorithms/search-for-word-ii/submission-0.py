class TrieNode:
    def __init__(self) -> None:
        self.children: dict = {}
        self.isWord: bool = False

    def addWord(self, word: str) -> None:
        node = self
        for char in word:
            if char not in node.children:
                child = TrieNode()
                node.children[char] = child
            node = node.children[char]
        node.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.addWord(word)


        ROWS = len(board)
        COLS = len(board[0])

        visited = set()
        res = set()

        def dfs(row: int, col: int, node: TrieNode, path: str):

            if not (0 <= row < ROWS and 0 <= col < COLS) or (row, col) in visited or board[row][col] not in node.children:
                return 

            visited.add((row, col))
            node = node.children[board[row][col]]
            path += board[row][col]
            if node.isWord:
                res.add(path)
            
            dfs(row + 1, col, node, path)
            dfs(row, col + 1, node, path)
            dfs(row - 1, col, node, path)
            dfs(row, col - 1, node, path)
            visited.remove((row, col))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")
        
        return list(res)
class Solution:
    def dfs(
        self,
        i: int,
        j: int,
        visited: list[list[int]],
        board: list[list[str]],
        row: int,
        col: int,
    ):
        if i == row or i < 0 or j == col or j < 0:
            return
        if visited[i][j] == 1 or board[i][j] == "X":
            return
        visited[i][j] = 1
        for x, y in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
            dx, dy = x + i, y + j
            self.dfs(dx, dy, visited, board, row, col)

    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = len(board)
        cols = len(board[0])
        visited = [[0 for j in range(cols)] for i in range(rows)]
        for i in range(rows):
            for j in range(cols):
                if i == 0 or i == (rows - 1) or j == 0 or j == (cols - 1):
                    if board[i][j] == "X":
                        continue
                    self.dfs(i, j, visited, board, rows, cols)
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O" and visited[i][j] == 0:
                    board[i][j] = "X"


board = [
    ["X", "X", "X", "X", "X"],
    ["X", "O", "O", "X", "O"],
    ["X", "X", "O", "X", "O"],
    ["X", "O", "X", "O", "X"],
    ["O", "O", "X", "X", "X"],
]

s = Solution().solve(board)
print(board)

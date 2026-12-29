class Solution:
    def dfs(
        self,
        i: int,
        j: int,
        grid: list[list[int]],
        rows: int,
        cols: int,
        visited: list[list[int]],
    ):
        if i == rows or i < 0 or j == cols or j < 0:
            return
        if visited[i][j] == 1 or grid[i][j] == 0:
            return
        visited[i][j] = 1
        for x, y in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
            dx, dy = x + i, y + j
            self.dfs(dx, dy, grid, rows, cols, visited)

    def numEnclaves(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = [[0 for _ in range(cols)] for _ in range(rows)]
        count = 0
        for i in range(rows):
            for j in range(cols):
                if i == 0 or i == (rows - 1) or j == 0 or j == (cols - 1):
                    if grid[i][j] == 0:
                        continue
                    self.dfs(i, j, grid, rows, cols, visited)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] != 0 and visited[i][j] != 1:
                    count += 1
        return count


grid = [[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]
s = Solution().numEnclaves(grid=grid)
print(s)

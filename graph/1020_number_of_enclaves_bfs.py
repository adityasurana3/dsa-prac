from collections import deque


class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = [[0 for _ in range(cols)] for _ in range(rows)]
        count = 0
        queue = deque()
        for i in range(rows):
            for j in range(cols):
                if i == 0 or i == (rows - 1) or j == 0 or j == (cols - 1):
                    if grid[i][j] == 1:
                        queue.append((i, j))
                        visited[i][j] = 1
        while len(queue) != 0:
            row, col = queue.popleft()
            for x, y in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                dx, dy = x + row, y + col
                if dx == rows or dx < 0 or dy == cols or dy < 0:
                    continue
                if visited[dx][dy] == 1:
                    continue
                if grid[dx][dy] == 1:
                    queue.append((dx, dy))
                    visited[dx][dy] = 1
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and visited[i][j] == 0:
                    count += 1
        return count


grid = [[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]

s = Solution().numEnclaves(grid=grid)
print(s)

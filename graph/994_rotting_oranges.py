from collections import deque
from copy import deepcopy


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        minutes = 0
        grid_copy = deepcopy(grid)
        fresh_oranges = 0
        queue = deque()
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    queue.append((i, j))
                elif grid[i][j] == 1:
                    fresh_oranges += 1

        while len(queue) != 0 and fresh_oranges > 0:
            minutes += 1
            total_rotten = len(queue)
            for _ in range(total_rotten):
                i, j = queue.popleft()
                # Loop to go Up, Down, Right, Left
                for dx, dy in [
                    (-1, 0),
                    (1, 0),
                    (0, 1),
                    (0, -1),
                ]:  # Up  # Down  # Right  # Left
                    new_i, new_j = i + dx, j + dy

                    if new_i < 0 or new_i == row or new_j < 0 or new_j == col:
                        continue
                    if grid_copy[new_i][new_j] == 0 or grid_copy[new_i][new_j] == 2:
                        continue
                    grid_copy[new_i][new_j] = 2
                    queue.append((new_i, new_j))
                    fresh_oranges -= 1
        if fresh_oranges > 0:
            return -1
        return minutes


grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]

result = Solution().orangesRotting(grid=grid)
print(result)

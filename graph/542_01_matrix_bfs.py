from collections import deque


class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        queue = deque()
        rows = len(mat)
        cols = len(mat[0])
        visited = [[0 for j in range(cols)] for i in range(rows)]
        distance = [[0 for j in range(cols)] for i in range(rows)]
        for i in range(rows):
            for j in range(cols):
                if mat[i][j] != 0:
                    continue
                visited[i][j] = 1
                queue.append((i, j, 0))
        while len(queue) != 0:
            i, j, dis = queue.popleft()
            distance[i][j] = dis
            for x, y in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                new_i, new_j = i + x, j + y
                if new_i == rows or new_i < 0 or new_j == cols or new_j < 0:
                    continue
                if visited[new_i][new_j] == 1:
                    continue
                queue.append((new_i, new_j, dis + 1))
                visited[new_i][new_j] = 1
        return distance


mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]
s = Solution().updateMatrix(mat=mat)
print(s)

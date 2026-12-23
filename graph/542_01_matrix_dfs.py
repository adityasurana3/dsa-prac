from copy import deepcopy


class Solution:
    def dfs(
        self,
        mat: list[list[int]],
        mat_copy: list[list[int]],
        visited: list[list[int]],
        row: int,
        col: int,
        count: int,
    ) -> int | None:
        if row == len(mat) or row < 0 or col == len(mat[0]) or col < 0:
            return None
        if visited[row][col] == 1:
            return None
        if mat[row][col] == 0:
            return count
        visited[row][col] = 1
        up = self.dfs(mat, mat_copy, visited, row - 1, col, count + 1)
        down = self.dfs(mat, mat_copy, visited, row + 1, col, count + 1)
        left = self.dfs(mat, mat_copy, visited, row, col - 1, count + 1)
        right = self.dfs(mat, mat_copy, visited, row, col + 1, count + 1)
        visited[row][col] = 0
        return min((x for x in (up, down, left, right) if x is not None), default=None)

    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        mat_copy = deepcopy(mat)
        for row in range(len(mat)):
            for col in range(len(mat[row])):
                if mat_copy[row][col] == 0:
                    continue
                visited = [[0 for _ in i] for i in mat]
                count = 0
                result = self.dfs(mat, mat_copy, visited, row, col, count)
                if result is not None:
                    mat_copy[row][col] = result
        return mat_copy


mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]

s = Solution().updateMatrix(mat)
print(s)

from collections import deque


class Solution:
    def floodFill(
        self, image: list[list[int]], sr: int, sc: int, color: int
    ) -> list[list[int]]:
        row = len(image)
        col = len(image[0])
        queue = deque()
        original_pixel = image[sr][sc]
        if image[sr][sc] == color:
            return image
        image[sr][sc] = color
        queue.append((sr, sc))
        while len(queue) != 0:
            length = len(queue)
            for _ in range(length):
                i, j = queue.popleft()
                for dx, dy in [
                    (-1, 0),
                    (1, 0),
                    (0, 1),
                    (0, -1),
                ]:
                    new_i, new_j = i + dx, j + dy
                    if new_i < 0 or new_i == row or new_j < 0 or new_j == col:
                        continue
                    if image[new_i][new_j] == color:
                        continue
                    if original_pixel == image[new_i][new_j]:
                        image[new_i][new_j] = color
                        queue.append((new_i, new_j))
        return image


image = [[0, 0, 0], [0, 0, 0]]
sr = 1
sc = 0
color = 2


s = Solution().floodFill(image, sr, sc, color)
print(s)

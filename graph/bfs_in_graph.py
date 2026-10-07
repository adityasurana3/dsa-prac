from collections import deque


class Solution:
    def bfs(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        starting_point = 0
        queue = deque()
        visited = [0] * n
        ans = []
        queue.append(starting_point)
        while len(queue) != 0:
            e = queue.popleft()
            ans.append(e)
            visited[e] = 1
            for node in adj[e]:
                if visited[node] == 0:
                    queue.append(node)
                    visited[node] = 1
        return ans


adj = [[2, 3, 1], [0], [0, 4], [0], [2]]

s = Solution()
res = s.bfs(adj)
print(res)

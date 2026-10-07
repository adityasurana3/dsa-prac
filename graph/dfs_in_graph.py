class Solution:
    def solve(
        self, adj: list[list[int]], ans: list, visited: list[int], node: int
    ) -> None | list[int]:
        if visited[node] == 1:
            return
        visited[node] = 1
        ans.append(node)
        for i in adj[node]:
            if visited[i] != 0:
                continue
            self.solve(adj, ans, visited, i)
        return ans

    def dfs(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        starting_point = 0
        visited = [0] * n
        ans = []
        return self.solve(adj, ans, visited, starting_point)


adj = [[2, 3, 1], [0], [0, 4], [0], [2]]

s = Solution()
res = s.dfs(adj)
print(res)

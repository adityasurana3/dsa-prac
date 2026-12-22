class Solution:
    def dfs(
        self, adj: list[list[int]], visited: list[int], node: int, parent: int
    ) -> bool:
        visited[node] = 1
        for adjNode in adj[node]:
            if visited[adjNode] == 0:
                ans = self.dfs(adj, visited, adjNode, node)
                if ans == True:
                    return True
            elif visited[adjNode] == 1 and adjNode != parent:
                return True
        return False

    def isCycle(self, adj: list[list[int]]) -> bool:
        visited = [0] * len(adj)
        for i in range(len(adj)):
            if visited[i] == 1:
                continue
            if self.dfs(adj, visited, i, -1) == True:
                return True
        return False


adj = [[1, 2], [0, 2], [0, 1, 3], [2]]
result = Solution().isCycle(adj)
print(result)

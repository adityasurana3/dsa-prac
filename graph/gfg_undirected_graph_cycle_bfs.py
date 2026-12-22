from collections import deque


class Solution:
    def isCycle(self, adj: list[list]) -> bool:
        # Code here
        queue = deque()
        visited_list = [0] * len(adj)
        for i in range(len(adj)):
            if visited_list[i] == 1:
                continue
            queue.append((i, -1))
            visited_list[i] = 1
            while len(queue) != 0:
                node, parent = queue.popleft()
                for adjNode in adj[node]:
                    if visited_list[adjNode] == 0:
                        queue.append((adjNode, node))
                        visited_list[adjNode] = 1
                    else:
                        if adjNode != parent:
                            return True
        return False


adj = [[1, 2], [0, 2], [0, 1, 3], [2]]

result = Solution().isCycle(adj=adj)

print(result)

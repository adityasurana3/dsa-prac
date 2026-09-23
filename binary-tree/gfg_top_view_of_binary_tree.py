from collections import deque


class Node:
    def __init__(
        self, val: int, left: int | None = None, right: int | None = None
    ) -> None:
        self.data = val
        self.left = left
        self.right = right


class Solution:
    def topView(self, root: "Node") -> list[int]:
        result = {}
        queue = deque([])
        queue.append((root, 0))
        while len(queue) != 0:
            node, line = queue.popleft()
            if line not in result:
                result[line] = node.data
            if node.left is not None:
                queue.append((node.left, line - 1))
            if node.right is not None:
                queue.append((node.right, line + 1))
        return list(dict(sorted(result.items(), key=lambda res: res[0])).values())


node = Node(
    10,
    left=Node(20, left=Node(40), right=Node(60)),
    right=Node(30, left=Node(90), right=Node(100)),
)


s = Solution().topView(node)
print(s)

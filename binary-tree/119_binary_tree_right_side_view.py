from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None) -> None:
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rightSideViewBFS(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        result = {}
        queue = deque([])
        queue.append((root, 0))
        while len(queue) != 0:
            node, line = queue.popleft()
            result[line] = node.val
            line += 1
            if node.left is not None:
                queue.append((node.left, line))
            if node.right is not None:
                queue.append((node.right, line))
        return list(dict(sorted(result.items(), key=lambda res: res[0])).values())


node = TreeNode(
    1,
    left=TreeNode(2, left=TreeNode(4, left=TreeNode(5))),
    right=TreeNode(3),
)
s = Solution()
print(s.rightSideView(node))

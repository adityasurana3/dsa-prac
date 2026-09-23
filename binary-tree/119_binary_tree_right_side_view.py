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

    def rightSideViewDFS(self, root: TreeNode | None) -> list[int]:
        def solve(root: TreeNode, num: str, result: list):
            if root is None:
                return
            if len(result) == num:
                result.append(root.val)
            if root.right is not None:
                solve(root.right, num + 1, result)
            if root.left is not None:
                solve(root.left, num + 1, result)
            return result

        result = []
        return solve(root, 0, result)


node = TreeNode(
    3,
    left=TreeNode(2, left=TreeNode(4, right=TreeNode(1)), right=TreeNode(6)),
    right=TreeNode(9, left=TreeNode(8), right=TreeNode(5)),
)
s = Solution()
print(s.rightSideViewBFS(node))
print(s.rightSideViewDFS(node))

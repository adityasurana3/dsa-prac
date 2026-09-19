class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def solve(self, node: TreeNode) -> int:
        if node is None:
            return 0

        lf = max(0, self.solve(node.left))
        rh = max(0, self.solve(node.right))
        self.maxi = max(self.maxi, (lf + rh + node.val))
        return node.val + max(lf, rh)

    def maxPathSum(self, root: TreeNode | None) -> int:
        self.maxi = float("-inf")
        self.solve(root)
        return self.maxi


root = TreeNode(
    -20,
    left=TreeNode(val=19),
    right=TreeNode(val=30, left=TreeNode(25), right=TreeNode(17)),
)

solution = Solution()
result = solution.maxPathSum(root)

print(result)
assert result == 72

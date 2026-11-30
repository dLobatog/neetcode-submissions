# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from functools import cache
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # two directly linked homes meanas
        # if you robbed node, can't rob next
        # if you robbed previous, can't rob now but can rob next
        # initially, can decide whether to steal or not steal

        @cache
        def dfs(node, canSteal):
            if not node:
                return 0

            notStealing = dfs(node.left, True) + dfs(node.right, True)
            stealing = 0
            if canSteal:
                stealing = node.val + dfs(node.left, False) + dfs(node.right, False)

            return max(notStealing, stealing)

        return max(dfs(root, True), dfs(root, False))
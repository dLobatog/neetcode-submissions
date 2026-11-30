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
        def dfs(node):
            if not node:
                return (0, 0)

            lSteal, lSkip = dfs(node.left)
            rSteal, rSkip = dfs(node.right)

            stealing = node.val + lSkip + rSkip
            notStealing = max(lSteal, lSkip) + max(rSteal, rSkip)

            return stealing, notStealing
        return max(dfs(root))
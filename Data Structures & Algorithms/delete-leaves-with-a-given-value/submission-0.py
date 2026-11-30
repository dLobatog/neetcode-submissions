# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        def dfs(node): # l, r, then center
            if not node:
                return None

            node.left = dfs(node.left) 
            node.right = dfs(node.right)

            if node.left == None and node.right == None and node.val == target:
                # must be removed
                return None

            return node

        return dfs(root)
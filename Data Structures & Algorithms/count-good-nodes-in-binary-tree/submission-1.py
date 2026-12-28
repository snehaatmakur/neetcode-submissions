# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, prev_val):
            if not node:
                return 0
            
            if node.val >= prev_val:
                left = dfs(node.left, node.val)
                right = dfs(node.right, node.val)
                return 1 + left + right
            else:
                left = dfs(node.left, prev_val)
                right = dfs(node.right, prev_val)
                return left + right
        
        return dfs(root, root.val)

        
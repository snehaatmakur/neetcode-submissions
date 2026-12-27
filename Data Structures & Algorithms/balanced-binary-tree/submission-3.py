# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node):
            if not node:
                return 0

            left_tree = dfs(node.left)
            if left_tree == -1:
                return -1

            right_tree = dfs(node.right)
            if right_tree == -1:
                return -1
            
            if abs(left_tree - right_tree) > 1:
                return -1

            # Otherwise, return the actual height of this subtree
            return 1 + max(left_tree, right_tree)

        return dfs(root) != -1

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        tree1 = []
        tree2 = []
        
        def inorder(node, tree_list):
            if not node:
                tree_list.append(None)
                return
            
            tree_list.append(node.val)
            inorder(node.left, tree_list)
            inorder(node.right, tree_list)
        
        inorder(p, tree1)
        inorder(q, tree2)
        return tree1 == tree2
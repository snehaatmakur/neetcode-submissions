# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:  
        tree = []

        def inorder(node):
            if not node or len(tree) == k:
                return 
            
            inorder(node.left)
            
            if len(tree) < k:
                tree.append(node.val)
                inorder(node.right)
        
        inorder(root)
        return tree[k-1]


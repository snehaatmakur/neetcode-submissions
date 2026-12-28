# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if not root:
            return []
        out, q = [], deque([root])
        while q:
            out.append([n.val for n in q])
            q = deque([kid for n in q for kid in (n.left, n.right) if kid])
        return out

        
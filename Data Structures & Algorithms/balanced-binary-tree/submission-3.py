# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def post_order(node):
            height = 1
            if not node:
                return 0
            
            h1 = post_order(node.left)
            h2 =post_order(node.right)

            if h1 ==-1 or h2 == -1:
                return -1
            if abs(h2-h1) >1:
                return -1 
            height += max(h1, h2)
            return height
        if post_order(root) == -1:
            return False
        else:
            return True
from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None

        def level_order(node):
        
            q = deque()
            q.append(node)

            while q:
                node = q.popleft()
                if node.left: q.append(node.left) 
                if node.right: q.append(node.right) 
                node.left, node.right = node.right, node.left
        level_order(root)

        return root
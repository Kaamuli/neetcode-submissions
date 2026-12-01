# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        def pre_order_iterative(node):
            depth = 0
            max_depth = 0
            stk = [(node,depth)]
            while stk:
                (node,depth) = stk.pop()
                print(node)
                depth += 1
                max_depth = max(depth,max_depth)
                if node.right: stk.append((node.right,depth))
                if node.left: stk.append((node.left, depth))
            return max_depth
        
        return pre_order_iterative(root)
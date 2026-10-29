# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        curr_depth = {0}

        def dfs(node, v):
            if node is None:
                return
            curr_depth.add(v)
            dfs(node.left, v+1)
            dfs(node.right, v+1)

        dfs(root, 1)
        return max(curr_depth)

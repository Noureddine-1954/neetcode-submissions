# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        new_root = TreeNode(root.val)
        new_stack, stack = [new_root], [root]

        while stack:
            node = stack.pop()
            new_node = new_stack.pop()

            if node.right:
                stack.append(node.right)
                new_node.left = TreeNode(node.right.val)
                new_stack.append(new_node.left)

            if node.left:
                stack.append(node.left)
                new_node.right = TreeNode(node.left.val)
                new_stack.append(new_node.right)

        return new_root
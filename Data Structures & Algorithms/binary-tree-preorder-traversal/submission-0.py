# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        l = []
        def helper(root,l):
            if root:
                l.append(root.val)
                helper(root.left,l)
                helper(root.right,l)
        helper(root,l)
        return l
            
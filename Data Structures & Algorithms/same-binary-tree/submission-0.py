# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        check = True
        def dfs(left,right):
            nonlocal check
            if not left and not right:
                return 0
            if not left:
                check = False
                return 1
            if not right:
                check = False
                return 1
            if left.val != right.val:
                check = False
                return 1
            dfs(left.left,right.left)
            dfs(left.right,right.right)
        dfs(p,q)
        return check
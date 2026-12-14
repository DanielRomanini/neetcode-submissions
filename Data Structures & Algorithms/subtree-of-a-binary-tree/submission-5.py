# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution: 
    def isSameTree(self,x,y):
        check = True
        def dfs(left,right):
            nonlocal check
            if not left and not right:
                return
            if not left or not right:
                check = False
                return
            if left.val != right.val:
                check = False
                return
            dfs(left.left,right.left)
            dfs(left.right,right.right)
        dfs(x,y)
        return check
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        check = False
        def dfs(root):
            nonlocal check
            if check:
                return
            if not root:
                return
            if root.val == subRoot.val:
                if self.isSameTree(root,subRoot):
                    check = True

            dfs(root.left)
            dfs(root.right)
        dfs(root)
        return check
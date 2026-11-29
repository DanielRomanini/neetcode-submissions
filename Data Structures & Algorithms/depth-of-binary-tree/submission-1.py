# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #depth first search
        #increase count everytime queue is emptied

        maxDepth = 0
        calls = 0
        if not root:
            return maxDepth

        def dfs(root,depth):
            nonlocal maxDepth
            if(root):
                depth += 1
            if not root:
                return
            dfs(root.left,depth)
            dfs(root.right,depth)
            if(depth>maxDepth):
                maxDepth = depth

            return maxDepth

        return dfs(root,0)



        
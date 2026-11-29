# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
            queue = deque()
            queue.append(root)
            if(not root):
                return None
            def bfs():
                while(len(queue)>0):
                    cur = queue.popleft()
                    temp = cur.left
                    cur.left = cur.right
                    cur.right = temp
                    if(cur.left):
                        queue.append(cur.left)
                    if(cur.right):
                        queue.append(cur.right)
            bfs()
            return root
                
                
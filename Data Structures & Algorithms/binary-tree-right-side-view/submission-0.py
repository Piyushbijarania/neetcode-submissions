# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        if not root:
            return []
        q = deque([root])
        while q:
            qLen = len(q)
            node = None
            for i in range(qLen):  
                curr = q.popleft()  
                if curr:
                    node = curr
                    q.append(curr.left)
                    q.append(curr.right)
            if node:
                res.append(node.val)
        return res
                
                


        
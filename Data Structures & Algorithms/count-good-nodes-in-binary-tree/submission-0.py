# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        cnt = 0
        q = deque([(root, root.val)])
        while q:
            cur, max_val = q.popleft()
            if cur.val >= max_val:
                cnt += 1
            max_val = max(max_val, cur.val)
            if cur.left:
                q.append((cur.left, max_val))
            if cur.right:
                q.append((cur.right, max_val))
        return cnt
            
            
        
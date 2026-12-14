# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        if not root:
            return []
        queue = deque([root])
        while queue:
            level_size = len(queue)
            curr = []
            for i in range(level_size):

                cur = queue.popleft()
                curr.append(cur.val)
                if cur.left:
                    left = cur.left
                    queue.append(left)
                if cur.right:
                    right = cur.right
                    queue.append(right)
            ans.append(curr)
        return ans




        
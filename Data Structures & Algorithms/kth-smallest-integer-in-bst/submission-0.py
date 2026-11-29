# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        smallest = float("inf")

        def dfs(root):
            nonlocal smallest
            if not root:
                return 0

            if root.val < smallest:
                smallest = root.val

            dfs(root.left)

        dfs(root)
        return smallest - 1 + k

        
        

        
        
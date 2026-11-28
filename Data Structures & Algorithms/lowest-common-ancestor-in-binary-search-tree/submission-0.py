# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        # unique nodes!

        def find(root, r):
            if not root:
                return False
            if root.val == r.val:
                return True
            
            return find(root.left, r) or find(root.right, r)

        if not root:
            return None
        
        # one of p / q is the curr. root
        if root.val == p.val or root.val == q.val:
            return root

        # both right
        rightside = find(root.right, p) and find(root.right, q)
        if rightside:
            return self.lowestCommonAncestor(root.right, p, q)

        # both left
        leftside = find(root.left, p) and find(root.left, q)
        if leftside:
            return self.lowestCommonAncestor(root.left, p, q)

        return root
        
        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        def preorder(mg):
            if mg is None:
                return None
            result.append(mg.val)
            preorder(mg.left)
            preorder(mg.right)
        preorder(root)
        return result
        
        

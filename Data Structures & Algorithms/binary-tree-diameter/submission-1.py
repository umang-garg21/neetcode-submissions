# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # recursive max diameter

        if root is None:
            return 0

        res=0
        def dfs(node):
            
            nonlocal res
            left_dia, right_dia = 0,0
            if node.left:
                left_dia= dfs(node.left)
            if node.right:
                right_dia= dfs(node.right)

            cur_dia= left_dia+ right_dia
            res= max(res, cur_dia)
            print("node.val", node.val)
            print("cur_dia, res", cur_dia, res)

            return 1+ max(left_dia, right_dia)

        
        _= dfs(root)

        print("Res", res)
        return res








            


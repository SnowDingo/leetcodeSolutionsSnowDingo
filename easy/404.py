# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    count = 0
    def dfs(self, node, left):
        if(not node.left and not node.right ):
            if(left):
                self.count += node.val
        else:
            if(node.left):
                self.dfs(node.left, True)
            if(node.right):
                self.dfs(node.right, False)
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if(not root):
            return count
        self.count = 0
        self.dfs(root,False)
        return self.count
        
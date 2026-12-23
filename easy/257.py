# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    result = []
    def dfs(self,node, path):
        if(not node.left and not node.right):
            self.result.append(path)
            return
        else:
            if(node.left):
                self.dfs(node.left, path +"->"+ str(node.left.val))
            if(node.right):
                self.dfs(node.right, path + "->"+ str(node.right.val))
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        self.result = []
        if(root == None):
            return []
        self.dfs(root,str(root.val))
        return self.result
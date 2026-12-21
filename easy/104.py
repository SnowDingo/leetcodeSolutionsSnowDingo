# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def maxDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        if(not root):
            return 0
        stack= []
        stack.append(root)
        visited = []
        depthlist = []
        depthlist.append(1)
        count = 0
        while stack:
            node = stack.pop()
            depth = depthlist.pop()
            if(node not in visited ):
                visited.append(node)
                secondlayer = False
                if(node.left and node.left not in visited):
                    depth = depth +1
                    secondlayer = True
                    depthlist.append(depth)
                    stack.append(node.left)
                if(node.right and node.right not in visited):
                    if(not secondlayer):
                        depth = depth +1
                    depthlist.append(depth)
                    stack.append(node.right)
            count = max(count,depth)
        return count
        
        

        
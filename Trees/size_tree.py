#problem from GFG: Size of Binary Tree Link: https://practice.geeksforgeeks.org/problems/size-of-binary-tree/1


"""
Definition for Node
class Node:
    def _init_(self,val):
        self.data = val
        self.left = None
        self.right = None
"""
class Solution:
    def getSize(self, root):
        # code here
        if root == None:
            return 0
        
        left_size = self.getSize(root.left)
        right_size = self.getSize(root.right)
        
        return left_size + right_size + 1
#problem from GFG: Min and Max values in a Binary Tree Link: https://practice.geeksforgeeks.org/problems/min-and-max-value-in-a-binary-tree/1

''' Structure of binary tree node
class Node: 
    def __init__(self,val):
        self.data=val
        self.left=None
        self.right=None
'''
class Solution:
    def findMax(self, root):
        #code here
        if root == None:
            return float('-inf')
        
        left_max = self.findMax(root.left)
        right_max = self.findMax(root.right)
        
        return max(left_max, right_max, root.data)
        
        
    def findMin(self, root):
        #code here
        if root == None:
            return float('+inf')
        
        left_min = self.findMin(root.left)
        right_min = self.findMin(root.right)
        
        return min(left_min, right_min, root.data)
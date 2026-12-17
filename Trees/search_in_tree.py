#problem link: https://practice.geeksforgeeks.org/problems/search-a-node-in-bst/1

'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def search(self, root, key):
        # code here
        if root is None:
            return False
        
        if root.data == key:
            return True
        
        left_search = self.search(root.left, key)
        right_search = self.search(root.right, key)
        
        if left_search == True or right_search == True:
            return True
        
        return False
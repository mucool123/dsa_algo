''' Structure of Binary Tree Node
class Node:
    def _init_(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def height(self, root):
        # code here
        if root == None:
            return -1
        
        left_ans = self.height(root.left)
        right_ans = self.height(root.right)
        
        return max(left_ans, right_ans) + 1
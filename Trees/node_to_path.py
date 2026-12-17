# https://www.interviewbit.com/problems/path-to-given-node/

# Definition for a  binary tree node
# class TreeNode:
#    def __init__(self, x):
#        self.val = x
#        self.left = None
#        self.right = None

class Solution:
    # @param A : root node of tree
    # @param B : integer
    # @return a list of integers
    def solve(self, A, B):
        ans = []
        
        self.path(A,B,ans)
        
        ans.reverse()
        
        return ans
        
    def path(self, root, key, ans):
        
        if root is None:
            return False
            
        if root.val == key:
            ans.append(root.val)
            return True
            
        left_ans = self.path(root.left, key, ans)
        right_ans = self.path(root.right, key, ans)
        
        if left_ans or right_ans:
            ans.append(root.val)
            
        return left_ans or right_ans
        

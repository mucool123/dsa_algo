#problem from GFG: Sum of all the numbers that are formed from root to leaf paths Link: https://practice.geeksforgeeks.org/problems/sum-of-all-numbers-formed-from-root-to-leaf-paths/1



class Solution:
    def sumBT(self, root):
        #code here
        if root == None:
            return 0
        
        left_sum = self.sumBT(root.left)
        right_sum = self.sumBT(root.right)
        
        return left_sum + right_sum + root.data
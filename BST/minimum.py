#GFG problem: https://practice.geeksforgeeks.org/problems/minimum-element-in-bst/1



class Solution:
    def minValue(self, root):
        # code here
        if root is None:
            return float('+inf')
        else:
            return min(self.minValue(root.left), root.data)
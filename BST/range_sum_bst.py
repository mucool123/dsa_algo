#leetcode 938: https://leetcode.com/problems/range-sum-of-bst/description/  




# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if root == None:
            return 0

        if root.val <= high and root.val >= low:
            return (
            root.val + 
            self.rangeSumBST(root.left, low, high) + 
            self.rangeSumBST(root.right, low, high)
            )

        elif root.val > high:
            return self.rangeSumBST(root.left, low, high)

        else:
            return self.rangeSumBST(root.right, low, high)
#leetcode 700: https://leetcode.com/problems/search-in-a-binary-search-tree/description/


class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:

        if root == None:
            return None

        if root.val == val:
            return root

        if root.val < val:
            return self.searchBST(root.right, val)
        else:
            return self.searchBST(root.left, val)
#leetcode 144: Link: https://leetcode.com/problems/binary-tree-preorder-traversal/description/

class Solution:
    def preorder(self, root, ans):

        if root == None:
            return

        ans.append(root.val)
        self.preorder(root.left, ans)
        self.preorder(root.right, ans)

    def preorderTraversal(self, root: TreeNode | None) -> list[int]:

        ans = []
        
        self.preorder(root, ans)

        return ans
#leetcode 94: Link: https://leetcode.com/problems/binary-tree-inorder-traversal/description/

class Solution:

    def inorder(self, root, ans):

        if root == None:
            return

        self.inorder(root.left, ans)
        ans.append(root.val)
        self.inorder(root.right, ans)

    def inorderTraversal(self, root: TreeNode | None) -> list[int]:

        ans = []
        
        self.inorder(root, ans)

        return ans


        
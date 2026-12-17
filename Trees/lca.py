# https://www.interviewbit.com/problems/least-common-ancestor/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:

    def path(self, root, key, ans):
        if root == None:
            return False

        if root.val == key:
            ans.append(root)
            return True

        left_ans = self.path(root.left, key, ans)
        right_ans = self.path(root.right, key, ans)

        if left_ans or right_ans:
            ans.append(root)
            return True

        return left_ans or right_ans

    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        ans_p = []
        ans_q = []

        self.path(root, p.val, ans_p)
        self.path(root, q.val, ans_q)

        ans_p.reverse()
        ans_q.reverse()

        idx = 0

        while idx < len(ans_p) and idx < len(ans_q) and ans_p[idx] == ans_q[idx]:
            idx += 1

        return ans_p[idx-1]


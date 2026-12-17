class Solution:
    def checkKthBit(self, n, k):
        # code here
        mask = 1<<k
        return mask&n != 0
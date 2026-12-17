# Ques: https://leetcode.com/problems/number-of-1-bits/description/


class Solution:
    def isdigitset(self,n,i):
        mask = 1<<i
        return mask&n != 0
    def hammingWeight(self, n: int) -> int:
        counter = 0
        for i in range(32):
            if self.isdigitset(n,i):
                counter += 1

        return counter 
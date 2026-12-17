# Ques: https://leetcode.com/problems/find-kth-bit-in-nth-binary-string/description/


class Solution:
    def findstring(self, n):
        if n == 1:
            return "0"

        prev = self.findstring(n-1)

        inverted = "".join("1" if bit == "0" else "0" for bit in prev)

        return prev + "1" + inverted[::-1]

    def findKthBit(self, n: int, k: int) -> str:
        ans = self.findstring(n)
        return ans[k-1]
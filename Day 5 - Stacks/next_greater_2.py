#problem no 503 - Next Greater Element II

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        stack = []
        result = [-1]*n

        for i in range(n*2):
            index = i%n

            while stack and nums[index] > nums[stack[-1]]:
                popped = stack.pop()
                result[popped] = nums[index]

            if i < n:
                stack.append(index)

        return result


        


        
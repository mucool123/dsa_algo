#geeks for geek next greater element problem


class Solution:
    def nextLargerElement(self, arr):
        # code here
        stack = []
        result = [-1] * len(arr)
        
        for i in range(len(arr)):
            while stack and arr[stack[-1]] < arr[i]:
                popped = stack.pop()
                result[popped] = arr[i]
            stack.append(i)
                
        return result
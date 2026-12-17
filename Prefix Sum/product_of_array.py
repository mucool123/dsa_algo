#problem no 238 - product of array except self


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_mul = [0]*n
        suffix_mul = [0]*n
        prefix_mul[0] = nums[0]
        suffix_mul[n-1] = nums[-1]
        result = []

        #prefix mul
        for i in range(1,n):
            prefix_mul[i] = prefix_mul[i-1]*nums[i]

        for i in range(n-2,-1,-1):
            suffix_mul[i] = suffix_mul[i+1]*nums[i]

        result.append(suffix_mul[1])
        for i in range(1,len(nums)-1):
                number = prefix_mul[i-1]*suffix_mul[i+1]
                result.append(number)

        result.append(prefix_mul[n-2])

        return result

        


        
                
        
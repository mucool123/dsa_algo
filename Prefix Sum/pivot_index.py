#problem no 724 - pivot index




# approach using prefix sum and suffix sum
class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n= len(nums)
        prefix_sum = [0]*len(nums)
        suffix_sum = [0]*len(nums)
        prefix_sum[0] = nums[0]
        suffix_sum[n-1] = nums[n-1]

        for i in range(1,n):
            prefix_sum[i] = nums[i] + prefix_sum[i-1]
        for j in range(n-2, -1, -1):
            suffix_sum[j] = suffix_sum[j+1] + nums[i]

        for i in range(0,n):
            if prefix_sum[i] == suffix_sum[i]:
                return i

        return -1

        
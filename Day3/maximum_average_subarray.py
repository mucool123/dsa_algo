#643. Maximum Average Subarray I

#using brute force approach but time limit exceeded:
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
        max_sum = float("-inf")

        for i in range(len(nums) - k + 1):

            sum = 0

            for j in range(k):
                sum += nums[i + j]

            if sum > max_sum:
                max_sum = sum

        return max_sum / k



#optimized solution using sliding window technique
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        max_sum = float("-inf")
        window_range = 0

        for i in range(k):
            window_range += nums[i]
        
        max_sum = window_range

        for j in range(k, len(nums)):
            window_range += nums[j]
            window_range -= nums[j-k]

            if window_range > max_sum:
                max_sum = window_range

        return max_sum/k
        
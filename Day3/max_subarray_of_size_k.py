#Maximum subarray of size k from GeeksforGeeks

#Optimized solution using sliding window technique

class Solution:
    def maxSubarraySum(self, arr, k):
        # code here 
        max_sum = 0
        window_sum = 0
        
        for i in range(k):
            window_sum += arr[i]
            
        max_sum = window_sum
            
        for j in range(k,len(arr)):
            window_sum -= arr[j-k]
            window_sum += arr[j]
            
            if window_sum > max_sum:
                max_sum = window_sum
                
        return max_sum
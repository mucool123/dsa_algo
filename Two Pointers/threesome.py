#problem no 15 - 3sum

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)-2):
            
            if i>0 and nums[i] == nums[i-1]:
                continue

            left = i+1
            right = len(nums)-1

            #basic code
            while left<right:
                
                #sum is greater than 0
                if nums[i] + nums[left] + nums[right] > 0:
                    right -= 1

                #sum is less than 0
                elif nums[i] + nums[left] + nums[right] < 0:
                    left += 1

                #sum is 0
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    right -= 1
                    left += 1

                    while left<right and nums[right] == nums[right+1]:
                        right -= 1

                    while left<right and nums[left] == nums[left -1]:
                        left += 1

        
        return result

        
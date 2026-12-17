#1 problem 2 sum:

#Older approach:
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_map = {}

        for index, number in enumerate(nums):
            if target - number in hash_map:
                return index, hash_map.get(target-number)
            else:
                hash_map[number] = index


#New approach:
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_map={}
        for i in range(len(nums)):
            if target - nums[i] in hash_map:
                return i, hash_map.get(target - nums[i])
            else:
                hash_map[nums[i]] = i
        


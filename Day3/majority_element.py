#169 probelm leetcode majority element

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hash_map={}
        for i in range(len(nums)):
            if nums[i] in hash_map:
                hash_map[nums[i]] += 1
            else:
                hash_map[nums[i]] = 1

        max_value = 0
        max_count = 0   
        for key, value in hash_map.items():
            if value > max_count:
                max_value = key
                max_count = value

        return max_value

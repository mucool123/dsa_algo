#problem no 34 - find first and last position of element in sorted array

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def binary_search(is_first):
            low = 0
            high = len(nums) - 1
            ans = -1

            while low <= high:
                mid = (low+high)//2

                if nums[mid] == target:
                    ans = mid
                    if is_first:
                        high = mid - 1
                    else:
                        low = mid + 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return ans


        result = []

        result.append(binary_search(True))
        result.append(binary_search(False))

        return result

        
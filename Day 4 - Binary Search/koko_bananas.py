#problem no 875 - Koko Eating Bananas


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        ans = high

        while low <= high:
            sum = 0
            mid = (low+high)//2

            for i in range(len(piles)):
                sum = sum + ceil(piles[i]/mid)

            if sum <= h:
                ans = min(mid,ans)
                high = mid - 1

            elif sum > h:
                low = mid + 1

        return ans


        
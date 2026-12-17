#problem: https://leetcode.com/problems/kth-largest-element-in-an-array/


#Max Heap - its not optimal for this problem, but its a good way to understand the concept of max heap.
import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        klar = []

        for n in nums:
            heapq.heappush(klar,-n)

        k = k-1
        while k>0:
            heapq.heappop(klar)
            k -= 1

        return -klar[0]


#Min Heap - its the optimal solution for this problem.
import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        klar = []

        for n in nums:
            heapq.heappush(klar, n)

            if len(klar) > k:
                heapq.heappop(klar)

        return klar[0]
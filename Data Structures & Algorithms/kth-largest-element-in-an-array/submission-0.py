class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = [nums[0]]
        for i in range(1, len(nums)):
            if len(heap) >= k:
                if nums[i] >= heap[0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, nums[i])
            else:
                heapq.heappush(heap, nums[i])

        return heap[0]
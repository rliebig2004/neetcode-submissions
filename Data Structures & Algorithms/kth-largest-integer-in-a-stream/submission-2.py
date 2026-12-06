# Heap Solution
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minHeap, self.k = nums, k
        heapq.heapify(self.minHeap) #O(n) traversal time, O(1) in-place replacement
        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap) #pop smallest numbers until size of heap = k
        

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val) # add value
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        return self.minHeap[0]
        

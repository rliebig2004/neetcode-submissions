class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums

    def add(self, val: int) -> int:

        nums = self.nums
        nums.append(val)
        heap = defaultdict(int)
        count = self.k

        # find largest element
        for num in nums:
            heap[num] += 1

        print(heap)

        while count > 0:
            num, freq = max(heap.items(), key=lambda x: x[0])
            res = num
            count -= freq
            del heap[num]
        
        return res


        

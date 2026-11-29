class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # brute force solution: sort O(nlogn), then insert, and find: O(n)
        # Best solution: Min-heap of size k. Add O(n), insert O(logn), find O(1)
        self.heap=nums 
        self.k=k
        heapq.heapify(self.heap)
        while len(self.heap)> k:
            heapq.heappop(self.heap)
        #print("self.heap", self.heap)

    def add(self, val: int) -> int:
        # add the element to self.heap

        heapq.heappush(self.heap, val)
        while len(self.heap)>self.k:
            heapq.heappop(self.heap)

        #print("self.heap", self.heap)
        return self.heap[0]





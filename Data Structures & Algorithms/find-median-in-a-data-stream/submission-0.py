class MedianFinder:

    def __init__(self):
        self.minheap= []
        self.maxheap= []
        heapq.heapify(self.minheap)
        heapq.heapify(self.maxheap)

    def addNum(self, num: int) -> None:
        # default to adding to min heap, unless size of size diff>=1
        # maxheap stores all the smaller half of values
        # minheap stores all the bigger half of the values

        #strat: add to maxheap, swap if necessary, rebalance.
        heapq.heappush(self.maxheap, -num)
        

        if self.minheap and self.maxheap:
            max_in_maxheap = -self.maxheap[0]
            min_in_minheap = self.minheap[0]
            
            if max_in_maxheap> min_in_minheap:
                heapq.heappop(self.minheap)
                heapq.heappop(self.maxheap)
                heapq.heappush(self.minheap, max_in_maxheap)
                heapq.heappush(self.maxheap, -min_in_minheap)   
        
        l1, l2= len(self.maxheap), len(self.minheap)
        len_diff = l1 -l2
        if len_diff> 1:
            ele= -heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap, ele)
        elif len_diff< -1:
            ele= heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap, -1*ele)

    def findMedian(self) -> float:
        l1, l2= len(self.maxheap), len(self.minheap)
        len_diff = l1 -l2

        if len_diff==0:
            median= (self.minheap[0]-self.maxheap[0])/2
        elif len_diff==1:
            median= -self.maxheap[0]
        else: median = self.minheap[0]

        return median
        



        
        
        
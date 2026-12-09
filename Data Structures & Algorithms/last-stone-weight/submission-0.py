class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        if len(stones)==1:
            return stones[0]

        h= [-s for s in stones]
        import heapq
        heapq.heapify(h)

        # retrieve top-2 
        while len(h)>1:
            st1= heapq.heappop(h)
            st2= heapq.heappop(h)
        
            if st1< st2:
                heapq.heappush(h, st1-st2)

        if len(h)==1:
            return -heapq.heappop(h)
        else:
            return 0

        
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        from collections import deque, Counter
        import heapq

        count = Counter(tasks)
        heap= []
        q= deque()
        res=[]
        # insert everything with frequency using max heap (implemented using min-heap)
        for k, v in count.items():
            heap.append((-v, k))

        heapq.heapify(heap)
        
        time=0 
        while heap or q:
            
            time+=1 
            if heap:
                v,k = heapq.heappop(heap)
                res.append(k)

                if v<-1:
                    q.append((time+n, (v+1, k)))
                
            if q:
                t, pair = q[0]
                if t== time:
                    _, pair= q.popleft()
                    heapq.heappush(heap, pair)


        return time
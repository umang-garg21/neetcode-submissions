class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # brute force:sort O(nlogn) 
        
        # Max-heap of size k: O(N), return heap

        dist= [(x**2+y**2, i) for (i,[x,y]) in enumerate(points)]
        heap = [(-d, i) for (d,i) in dist]
        heapq.heapify(heap)
        #print("heap", heap)

        while len(heap)> k:
            heapq.heappop(heap)

        res=[]
        for i in range(len(heap)):
            neg_dist, i = heapq.heappop(heap)
            #print("points[i]", points[i])
            res.append(points[i])

        return res
        


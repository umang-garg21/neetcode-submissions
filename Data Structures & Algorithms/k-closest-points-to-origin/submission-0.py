class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        # streaming min-k
        # min-heap
        import numpy as np
        h=[]
        for pt in points:
            dist= np.sqrt(pt[0]**2 + pt[1]**2)
            print(dist)
            h.append((dist, pt))
            #print("h", h)

        heapq.heapify(h)
        #print("h", h)

        cnt=0
        res=[]
        
        while cnt<k:
            res.append(heapq.heappop(h)[1])
            cnt+= 1
    
        return res

       

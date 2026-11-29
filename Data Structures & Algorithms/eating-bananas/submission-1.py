class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        # [1 3 7 4 2 6 4]
        # eat slowest as you can, while still finishing in h hours.

        # each pile takes piles[i]//k +1 hours.
        # Sum over n(piles[i]//k +1) < h

        # Brute force:
        # try all values from k=1 to k= max(piles) --> O(n^2)

        # Binary search cutting --> O(nlogm)
        
        r= max(piles) #4
        l= 1
        res =r 
        while l<=r:
            mid= (l+r)//2
            print("mid,", mid)
            hrs=0
            for i, ele in enumerate(piles):
                hrs+= math.ceil(ele/ mid) 

            if hrs<=h: # check if can eat more slower
                r= mid-1
                res=min(mid, res)
            elif hrs>h: # eat faster
                l=mid+1
            
        return res
                
            




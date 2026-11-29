class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # find largest and 2nd largest stone.
        # 1st method. O(n^2) 
        # go thru the list, find largest, second largest and operate

        # 2nd method:max heap
        # retrieve top1 and 2 elements
        # making maxheap: O(N), fetching O(1), inserting O(logN)
        
        stones= [-x for x in stones]
        print("Stones", stones)
        heapq.heapify(stones)
        while stones:
            if len(stones)== 1:
                return -1*stones[0]
            else:
                print("heap stones", stones)
                top1= heapq.heappop(stones)
                top2= heapq.heappop(stones)
                print("top1, top2", top1, top2)
                ele= -1*(top1-top2)
                if ele==0:
                    continue
                else:
                    heapq.heappush(stones, -1*ele)
                
        return 0

        


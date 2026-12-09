class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        lst = [-num for num in nums]
        heapq.heapify(lst)


        cnt=0
        while cnt<k-1:
            heapq.heappop(lst)
            cnt+=1

        return -heapq.heappop(lst)
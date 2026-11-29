class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        # heap solution: n +klogn
        return heapq.nlargest(k, nums)[-1]
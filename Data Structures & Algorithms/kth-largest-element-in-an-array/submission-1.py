class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums)-k
        # heap solution: n +klogn
        #return heapq.nlargest(k, nums)[-1]
        l,r = 0, len(nums)-1
        # general O(n)
        pivot = r
        marker= l

        def quickselect(l, r):
            marker, pivot = l, r
            for i in range(l,r):
                if nums[i]<= nums[pivot]:
                    nums[marker], nums[i]= nums[i], nums[marker]
                    marker+= 1
            nums[marker], nums[pivot]= nums[pivot], nums[marker]
        
            if marker< k: # search right
                return quickselect(marker+1, r)
            elif marker>k:
                return quickselect(l, marker-1)
            else: return nums[marker]
        
        return quickselect(0, len(nums)-1)



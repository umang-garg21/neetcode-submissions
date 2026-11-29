class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left=0
        right= len(nums)-1
        while left<=right:

            center_idx =(left+right)//2
            ele= nums[center_idx]
            #print("ele", ele)
            if ele == target:
                return center_idx
            elif ele < target:
                left= center_idx+1
            else: right = center_idx-1

        return -1
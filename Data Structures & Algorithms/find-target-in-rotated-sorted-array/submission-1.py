class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # IDEA IS TO TRAP THE TARGET IN LEFT SORTED ARRAY.
        # UNTIL THEN MOVE RIGHT. 
        # check if target is where between nums[left] and num[right] 
        #if nums[left]<target < nums[mid]; search left else move right.

        left=0
        right= len(nums)-1

        while left<= right:
            if nums[left]== target:
                return left

            mid= (left+right)//2
            if nums[mid] == target:
                return mid
            elif (nums[left]< target < nums[mid]) :
                right=mid
            elif (nums[left]> nums[mid]):
                if target< nums[mid]:
                    right= mid
                else:
                    left= mid+1
            else:
                left= mid+1

        return -1
            



class Solution:
    def findMin(self, nums: List[int]) -> int:
        # right is smaller than left
        # if center is greater than both right and left, shift to right
        # if center is smaller than left and right, shift to left
        # when left and right meet, that is min
        res= nums[0]
        left =0
        right = len(nums)-1

        while left<= right:
            if nums[left]<= nums[right]:
                if nums[left]< res:
                    res= nums[left]
                    break

            mid = (left+right)//2
            res= min(res, nums[mid])
            print("left, right ,mid", left, right, mid)
            if nums[mid] >= nums[left]:
                left= mid+1
            elif nums[mid] < nums[right]:
                right= mid
            
        return res



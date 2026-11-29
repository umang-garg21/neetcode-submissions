class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_arr=[1]*len(nums)
        postfix_arr=[1]*len(nums)
        #postfix_arr[len(nums)-1] = nums[len(nums)-1]

        for i in range(1, len(nums)):
            print("i", i)
            print("prefix_arr[i-1], nums[i-1]", prefix_arr[i-1], nums[i-1])
            prefix_arr[i]= prefix_arr[i-1] * nums[i-1]
            postfix_arr[len(nums)-i-1]= postfix_arr[len(nums)-i] * nums[len(nums)-i]

        print("prefix arr", prefix_arr)
        print("postfix arr", postfix_arr)

        res=[1]* len(nums)
        for i in range(len(nums)):
            res[i] = prefix_arr[i] *postfix_arr[i]

        return res


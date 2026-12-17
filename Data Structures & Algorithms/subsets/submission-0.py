class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res= []

        def dfs(i, arr):
            
            nonlocal res
            # left do not include
            # right include
            left, right = arr.copy(), arr.copy()
            right.append(nums[i]) 
            
            if i< len(nums)-1:
                dfs(i+1, left)
                dfs(i+1, right)
            else:
                res.append(left)
                res.append(right)
            
            return 

        dfs(0, [])

        return res

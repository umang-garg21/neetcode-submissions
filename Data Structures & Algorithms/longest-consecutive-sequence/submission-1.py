class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #LONG SOLUTION-1
        # maintain a list of consecutive sequences
        # if an element can be added to existing, add
        # update min and max of that sequence
        # exhaust the list
        # final merge if any sequences can be merged
        # report the longest subsequence

        # Short-solution-2
        # convert to set
        # start traversing the set, if the lower-bound doesn't exist=> new subsequence
        # keep traversing the set as long as you can find current_num+1
        # update longest subsequence 

        nums = set(nums)
        longest_sublen=0

        for num in nums:
            if num-1 not in nums:
                curr_num=num
                sublen= 1
            
                while curr_num+1 in nums:
                    curr_num+= 1
                    sublen+=1
            
                longest_sublen= max(longest_sublen, sublen)

        return longest_sublen









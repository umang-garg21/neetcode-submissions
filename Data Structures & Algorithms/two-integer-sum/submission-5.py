class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map= dict()
        # flag=0
        # index1, index2= None, None
        # for i, num in enumerate(nums):
        #     if flag==0 and target%2==0 and num==target/2:
        #         index1= i
        #         flag=1
        #         #print("i", i)
        #     else:
        #         if flag==1 and num==target/2:
        #             index2= i
        #             #print("i", i)
        #             break
        #         else:
        #             hash_map[num] = i
        
        # if flag==1 and index2 is not None:
        #     return [index1, index2]
        # else:
        #     for num in hash_map.keys():
        #         if target-num in hash_map.keys():
        #             temp1= hash_map[num]
        #             temp2= hash_map[target-num]
        
        # if temp1< temp2:
        #     return [temp1, temp2]
        # else:
        #     return [temp2, temp1]

        store={}
        for i, num in enumerate(nums):
            diff= target-num
            if diff in store.keys():
                return [store[diff], i]
            else:
                store[num] =i
        
        return [None, None]
                

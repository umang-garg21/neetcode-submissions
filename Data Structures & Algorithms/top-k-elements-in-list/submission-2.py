class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Solution 1
        
        # Store in dict :: integer: count
        # sort values and get sorted indices
        # return top k keys using these sorted indices
        
        # store={}
        # for num in nums:
        #     if num in store:
        #         store[num]+= 1
        #     else:
        #         store[num] = 1

        # #print("store", store)
        # # sort and get sorted indices of values
        # values = list(store.values())
        # #print(values)
        
        # # indexed_values= list(enumerate(values))
        # # indexed_values.sort(key=lambda x: x[1], reverse=True)
        # # #print("indexed values", indexed_values)
        # # sorted_indices =[index for index, freq in indexed_values]
        # # #print("Sorted indices", sorted_indices)

        # # keys= list(store.keys())
        # # fetch_keys=[]
        # # for i in range(k):
        # #     fetch_keys.append(keys[sorted_indices[i]])

        # alternate O(NlogN) fast
        # # return fetch_keys
        # unique_keys = list(store.keys())
        # unique_keys.sort(key=lambda x:store[x], reverse=True)

        # return unique_keys[:k]

        # Solution 2: O(N)

        store_map= dict() # num: count
        for i, num in enumerate(nums):
            store_map[num] = store_map.get(num, 0) + 1
        #print("store_map", store_map)
        buckets = [[] for i in range(len(nums)+1)]
        
        for num, count in store_map.items():
            buckets[count].append(num)
        
        #print("buckets", buckets)
        cnt=0
        top_k =[]
        # read from back:
        
        cntr=0
        # flatten the buckets
        for i in range(len(buckets)):
            elements = buckets[len(buckets)-1-i]
            for ele in elements:
                if cntr< k:
                    top_k.append(ele)
                    cntr+= 1
                else: break
            if cntr>=k:
                break
                
        return top_k





        


            




        
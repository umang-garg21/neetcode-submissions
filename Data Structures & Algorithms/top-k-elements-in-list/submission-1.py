class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Solution 1
        
        # Store in dict :: integer: count
        # sort values and get sorted indices
        # return top k keys using these sorted indices
        
        store={}
        for num in nums:
            if num in store:
                store[num]+= 1
            else:
                store[num] = 1

        #print("store", store)
        # sort and get sorted indices of values
        values = list(store.values())
        #print(values)
        
        # indexed_values= list(enumerate(values))
        # indexed_values.sort(key=lambda x: x[1], reverse=True)
        # #print("indexed values", indexed_values)
        # sorted_indices =[index for index, freq in indexed_values]
        # #print("Sorted indices", sorted_indices)

        # keys= list(store.keys())
        # fetch_keys=[]
        # for i in range(k):
        #     fetch_keys.append(keys[sorted_indices[i]])

        # return fetch_keys
        unique_keys = list(store.keys())
        unique_keys.sort(key=lambda x:store[x], reverse=True)

        return unique_keys[:k]

        # Solution 2: O(N)



        


            




        
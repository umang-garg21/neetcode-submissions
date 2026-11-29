class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_map=set()
        for num in nums:
            if num in hash_map:
                return True
            else:
                hash_map.add(num)
        
        return False
        
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs)==0:
            return []
        elif len(strs)==1:
            return[strs]
        
        store=dict() #anagram set --> words in a list.
        
        for i, word in enumerate(strs):
            count = [0]*26
            for letter in word:
                count[ord(letter)-97]+= 1
            
            count= tuple(count)
            if count in store.keys():
                store[count].append(word)
            else:
                store[count] = [word]
        
        result= []
        for v in store.values():
            result.append(v)
        
        return result


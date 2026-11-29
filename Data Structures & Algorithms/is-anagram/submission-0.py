class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1, map2= dict(), dict()
        if len(s) != len(t):
            return False

        for letter in s:
            if letter not in map1: 
                map1[letter] = 1
            else:
                map1[letter]+= 1
        for letter in t:
            if letter not in map2: 
                map2[letter] = 1
            else:
                map2[letter]+= 1
        
        if map1 == map2:
            return True
        
        return False

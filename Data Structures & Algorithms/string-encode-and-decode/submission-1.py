class Solution:

    def encode(self, strs: List[str]) -> str:
        # prepend the length of string with delimiter
        res= ""
        for s in strs:
            res+= str(len(s))+ "#" + s
        return res

    def decode(self, s: str) -> List[str]:

        # run thru the string
        # stop at first delim "#", store all literals before as length of substring
        # fetch substring and store in strs
        #print("S", s)
        strs=[]
        len_subs=0; i=0; j=0
        while j< len(s):
            if s[j]!= "#":
                j+=1
            else:
                #print(s[i:j])
                len_subs= int(s[i:j])
                subs= s[j+1: j+1+len_subs]
                strs.append(subs)
                j= j+1+len_subs
                i=j
        return strs

            
            

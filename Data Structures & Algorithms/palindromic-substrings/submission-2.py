class Solution:
    def countSubstrings(self, s: str) -> int:
        i = 0 
        res = 0
        while i < len(s):
        #aaa
        #aaaa
            l,r = i,i
            while l >=0 and r < len(s) and s[l] == s[r]:
                res +=1
                l-=1
                r+=1
            




            l,r = i,i+1
            while l>=0 and r < len(s) and s[l] ==s[r]:
                l-=1
                r+=1
                res +=1

            i +=1

        return res

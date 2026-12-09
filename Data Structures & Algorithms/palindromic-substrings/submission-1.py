class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        for i in range(len(s)):
            l = r = i
            res += self.count(s,l,r)

            l = i
            r = l+1
            res += self.count(s,l,r)

        return res
    def count(self,s,l,r):
        res = 0
        while l>=0 and r<= len(s)-1 and s[l]==s[r]:
            res+=1
            l-=1
            r+=1
        return res
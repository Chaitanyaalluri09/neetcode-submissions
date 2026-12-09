class Solution:
    def isPalindrome(self, s: str) -> bool:
        res=""
        for i in s:
            if i.isalnum():
                res+=i.lower()
        k,j=0,len(res)-1
        while(k<j):
            if res[k]==res[j]:
                k+=1
                j-=1
            else:
                return False
        return True


class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        ans = ""
        while n>0:
            ans = str(n%2)+ans
            n = n//2
        for i in range(len(ans)-1):
            if ans[i] == ans[i+1]:
                return False
        return True
            
        

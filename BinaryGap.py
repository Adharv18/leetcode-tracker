class Solution:
    def binaryGap(self, n: int) -> int:
        ans = 0
        count = 0
        while n > 0:
            if n & 1:
                if count > 0:
                    ans = max(ans,count)
                count = 1
            elif count > 0:
                count += 1
            n = n >> 1
        return ans


        

        
        
        

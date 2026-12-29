class Solution:
    def countBits(self, n: int) -> list[int]:
        def setBits(n:int):
            count = 0
            i = 0
            while (1 << i) <= n:
                if n & (1 << i):
                    count += 1
                i += 1
            return count
        ans = []
        for i in range(n+1):
            ans.append(setBits(i))
        return ans4
        

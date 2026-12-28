class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        i = 0
        while (1 << i) <= n:
            if n & (1 << i) != 0:
                count += 1
            i += 1
        return count
        
        
        

class Solution:
    def isCovered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        seen = set()
        for rangee in ranges:
            for i in range(rangee[0],rangee[1]+1):
                seen.add(i)
        for i in range(left,right+1):
            if i not in seen:
                return False
        return True
        

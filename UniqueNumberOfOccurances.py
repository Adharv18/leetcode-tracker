from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = Counter(arr)
        ans = []
        for i in count:
            ans.append(count[i])
        seen = set(ans)
        if len(seen) == len(ans):
            return True
        return False
        
        

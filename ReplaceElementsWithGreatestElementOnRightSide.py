class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        mg = -1
        for i in range(len(arr)-1,-1,-1):
            mgg = arr[i]
            arr[i] = mg
            mg = max(mg,mgg)
        return arr
        

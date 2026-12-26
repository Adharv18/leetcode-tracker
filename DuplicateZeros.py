class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        newarr = []
        i = 0
        while len(newarr) < len(arr):
            if arr[i] == 0:
                newarr.append(0)
                newarr.append(0)
            else:
                newarr.append(arr[i])
            i += 1
        arr[:] = newarr[:len(arr)]
                
        

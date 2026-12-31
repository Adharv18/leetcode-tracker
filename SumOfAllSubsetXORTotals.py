class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        summ = 0
        for i in range(1 << len(nums)):
            subs = []
            for j in range(len(nums)):
                if i & (1 << j):
                    subs.append(nums[j])
            mg = 0
            for num in subs:
                mg = mg ^ num
            summ += mg
        return summ
        

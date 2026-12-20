class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        possibility1 = nums[0]*nums[1]*nums[-1]
        possibility2 = nums[-1]*nums[-2]*nums[-3]
        return max(possibility1,possibility2)
            


class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        count = 0
        for i in range(max(goal.bit_length(),start.bit_length())):
            numbit = (start >> i) & 1
            goalbit = (goal >> i) & 1
            if numbit != goalbit:
                count += 1
        return count
        
        

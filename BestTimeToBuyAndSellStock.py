class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minStock = prices[0]
        maxProfit = 0
        for i in range(len(prices)):
            minStock = min(minStock,prices[i])
            profit = prices[i]-minStock
            maxProfit = max(maxProfit,profit)
        return maxProfit

        

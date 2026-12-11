class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buyprice=float('inf')
        maxprofit=0
        for i in range(len(prices)):
            if buyprice>prices[i]:
                buyprice=prices[i]
            if prices[i]-buyprice>maxprofit:
                maxprofit=prices[i]-buyprice
        return maxprofit
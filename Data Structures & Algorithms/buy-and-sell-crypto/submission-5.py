class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        sell=0
        buy=prices[0]

        for i in range(1,len(prices)):
            buy=min(buy,prices[i])
            sell=max(sell,prices[i]-buy)

        return sell
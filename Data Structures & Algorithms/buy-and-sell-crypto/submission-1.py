class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        l=0
        for r in range(l+1,len(prices)):
            cur=0
            if prices[r]>prices[l]:
                cur+=prices[r]-prices[l]
                profit=max(cur,profit)
            else:
                l=r
        return profit

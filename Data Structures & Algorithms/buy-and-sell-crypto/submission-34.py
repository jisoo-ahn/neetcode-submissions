class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxpro = 0
        maxtemp = prices[len(prices)-1]
        for i in range(len(prices)-1,-1,-1):
            maxp = max(prices[i],maxtemp)
            maxtemp = maxp
            if maxpro < (maxp - prices[i]):
                maxpro = (maxp - prices[i])
        return maxpro

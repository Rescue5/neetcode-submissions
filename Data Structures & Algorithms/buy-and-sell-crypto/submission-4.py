class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        p1 = 0
        p2 = 1
        min_price = prices[p1]
        max_gain = 0

        while p1 <= p2 and p2 < len(prices):
            max_gain = max(prices[p2] - prices[p1], max_gain)
            if prices[p2] < prices[p1]:
                p1 = p2
                p2 = p1+1
                continue
            p2+=1
        
        return max_gain
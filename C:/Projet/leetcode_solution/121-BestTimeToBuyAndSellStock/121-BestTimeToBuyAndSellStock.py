# Last updated: 17/12/2026 21:37:03
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        best = 0

        for price in prices:
            if price < min_price:
                min_price = price
            best = max(best, price - min_price)
        return best
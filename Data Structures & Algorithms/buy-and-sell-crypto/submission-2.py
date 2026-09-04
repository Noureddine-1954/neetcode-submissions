class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profits = []

        for i in range(1, len(prices)):
            if min(prices[:i]) < prices[i]:
                profits += [-min(prices[:i]) + prices[i]]

        if profits:
            print(profits)
            return max(profits)
        else:
            return 0
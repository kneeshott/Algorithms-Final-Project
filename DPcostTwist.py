from functools import cache

class Solution:
    def maxProfit(self, k, prices, cost):

        @cache
        def dp(day, holding, k):

            if day == len(prices) or k == 0:
                return 0

            if holding:
                sell = prices[day] + dp(day + 1, False, k - 1)
                skip = -cost + dp(day + 1, True, k)
                return max(sell, skip)

            else:
                buy = -prices[day] - cost + dp(day + 1, True, k)
                skip = dp(day + 1, False, k)
                return max(buy, skip)

        return dp(0, False, k)

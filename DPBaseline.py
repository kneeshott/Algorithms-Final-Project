from functools import cache

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:

        @cache
        def dp(day, holding, k):

            if day == len(prices) or k == 0:
                return 0

            skip = dp(day + 1, holding, k)

            if holding:
                sell = prices[day] + dp(day + 1, False, k - 1)
                return max(sell, skip)

            else:
                buy = -prices[day] + dp(day + 1, True, k)
                return max(buy, skip)

        return dp(0, False, k)


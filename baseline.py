#Baseline Approach: Recursion
#Tawseef Jadid, Fahim Taleb, Nishat Salsabeel

class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        total_days = len(prices)

        def maxProfitCurrentDay(day, transactions, holding):
            if day == total_days:
                return 0
            if transactions == k and not holding:
                return 0
            
            #option 1: keep holding/do nothing
            current_best_option = maxProfitCurrentDay(day + 1, transactions, holding)

            #option 2: sell
            if holding:
                current_best_option = max(current_best_option, prices[day] + maxProfitCurrentDay(day + 1, transactions + 1, False))
            #option 3: buy
            elif transactions < k:
                current_best_option = max(current_best_option, maxProfitCurrentDay(day + 1, transactions, True) - prices[day])
            
            return current_best_option

        return maxProfitCurrentDay(0, 0, False)

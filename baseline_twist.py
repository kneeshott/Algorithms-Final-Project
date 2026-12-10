#Baseline Approach (with twist): Recursion
#Tawseef Jadid, Fahim Taleb, Nishat Salsabeel

class Solution:
    def maxProfit(self, k: int, prices: list[int], hold_cost: int = 0) -> int:
        total_days = len(prices)

        def maxProfitCurrentDay(day, transactions, holding):
            #no days left means no more options to choose for the day:
            if day == total_days:
                return 0
            #reached maximum number of transactions, and there is nothing left to sell: no more transactions allowed:
            if transactions == k and not holding:
                return 0
            
            #option 1: keep holding/do nothing (pay holding cost if we are holding)
            max_profit = maxProfitCurrentDay(day + 1, transactions, holding)
            if holding:
                max_profit -= hold_cost 

            #option 2: sell (no holding cost)
            if holding:
                max_profit = max(max_profit, prices[day] + maxProfitCurrentDay(day + 1, transactions + 1, False))
            
            #option 3: buy (pay holding cost)
            elif transactions < k:
                max_profit = max(max_profit, maxProfitCurrentDay(day + 1, transactions, True) - prices[day] - hold_cost)
            
            return max_profit

        return maxProfitCurrentDay(0, 0, False) 

# Algorithms-Final-Project

# Algorithms Final Project: Best Time to Buy and Sell Stock IV

CSC220 final project by Nishat Salsabeel, Tawseef Jadid, Fahim Taleb and Khalid Sobajo.

We solve [LeetCode 188](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/description/) with recursion, speed it up with dynamic programming (DP), and then add our own twist: a daily cost for holding the stock.

## The problem

Given a list of daily stock prices and a number `k`, find the maximum profit using at most `k` transactions. One transaction is a buy and the sell that follows it. You must sell before you can buy again.

**Example:** `k = 2, prices = [3, 2, 6, 5, 0, 3]` gives **7**. Buy at 2 and sell at 6 (+4), then buy at 0 and sell at 3 (+3).

**Why it isn't simple:** taking the first profit can waste a transaction. With `k = 1, prices = [1, 5, 3, 8]`, selling at 5 makes 4, but waiting to sell at 8 makes 7.

## Files

| File | What it does |
|---|---|
| `baseline.py` | Recursive solution to the original problem |
| `DPBaseline.py` | Improved DP solution to the original problem |
| `baseline_twist.py` | Recursive solution with the holding cost |
| `DPcostTwist.py` | DP solution with the holding cost |
| `edgetestcase.py` | Edge case tests for all four solutions |
| `test_and_benchmark.py` | Standard, edge and random tests, plus timings |

## Our approaches

| Approach | Time | Space |
|---|---|---|
| Recursion | O(2ⁿ) | O(n) |
| Dynamic programming | O(n·k) | O(n·k) |

Here, `n` is the number of days.

**Recursion:** on each day, we try every allowed choice: do nothing, buy (if we aren't holding a stock) or sell (if we are). Each call makes up to two more calls, so the work can double every day.

**Dynamic programming:** different choices often lead to the same state, meaning the same day, the same number of transactions left, and the same holding status. `@cache` saves the answer for each state, so we only solve it once. There are about `n × k × 2` states.

## Our twist: holding cost

You pay a fixed cost for each day you hold the stock. You pay on the day you buy and on each day you keep holding, but not on the day you sell.

This can change which trade is best. With `k = 1, prices = [1, 5, 3, 8]` and a cost of 2 per day:

| Trade | Gain | Holding cost | Profit |
|---|---|---|---|
| Buy at 1, sell at 8 | 7 | 6 | 1 |
| Buy at 1, sell at 5 | 4 | 2 | 2 |
| **Buy at 3, sell at 8** | 5 | 2 | **3** |

The twist doesn't add any new states, so the time and space complexity stay the same.

## How to run

You need Python 3.9 or newer. There is nothing else to install. Keep all the files in the same folder.

Run the edge case tests:

```
python edgetestcase.py
```

Run all the tests and timings (this takes a few minutes, because the recursive version is slow):

```
python test_and_benchmark.py
```

Use a solution in your own code:

```python
from DPBaseline import Solution
from DPcostTwist import Solution as TwistSolution

print(Solution().maxProfit(2, [3, 2, 6, 5, 0, 3]))   # 7
print(TwistSolution().maxProfit(1, [1, 5, 3, 8], 2)) # 3
```

## Test results

- **Edge cases:** 18 out of 18 tests passed. They cover prices that only fall, a single day, equal prices, two days, a `k` larger than needed, and holding costs that cancel out the profit or change the best trade.
- **Random cases:** each solution matched a separate brute-force checker on 500 out of 500 small random inputs.

## Timing results

Median of 5 runs on random prices in Python 3.13, with `k = n/2` (rounded down) except in the last row. Times will vary by computer.

| Days (n) | Recursion | DP |
|---|---|---|
| 10 | 0.13 ms | 0.01 ms |
| 15 | 4.1 ms | 0.03 ms |
| 20 | 128 ms | 0.05 ms |
| 25 | 4,162 ms | 0.11 ms |
| 28 | 33,427 ms | 0.12 ms |
| 1,000 (k = 100) | Not feasible | 95 ms |

Each extra day roughly doubles the recursive version's time, so DP's advantage grows with the input size.

## Known limitation

The DP solutions go one call deeper for each day. At around 1,000 days, this can pass Python's default recursion limit and cause a `RecursionError`. To run inputs that long, raise the limit first:

```python
import sys
sys.setrecursionlimit(10_000)
```

`test_and_benchmark.py` already does this.

## AI use

We used Claude to write the test and benchmark scripts, draft this README, make our presentation slides, and help explain the problem, time complexity and edge cases.

# Edge case tests for LeetCode 188 and the holding-cost twist
# Keep this file in the same folder as baseline.py, baseline_twist.py,
 
import builtins
from typing import List
 
# DPBaseline.py uses List without importing it (LeetCode does that for you).
# This line lets it run here too.
builtins.List = List
 
import baseline
import baseline_twist
import DPBaseline
import DPcostTwist
 
# Original problem: (name, k, prices, expected profit)
edge_cases = [
    ("Prices only fall", 2, [5, 4, 3, 2, 1], 0),
    ("Single day", 1, [5], 0),
    ("All prices equal", 2, [3, 3, 3, 3], 0),
    ("Two days, price rises", 1, [1, 5], 4),
    ("k larger than needed", 100, [1, 2, 3, 4, 5], 4),
]
 
# Twist: (name, k, prices, cost per day, expected profit)
twist_edge_cases = [
    ("Cost is 0 (same as original)", 2, [3, 2, 6, 5, 0, 3], 0, 7),
    ("Cost cancels out all profit", 2, [1, 2, 3, 4, 5], 1, 0),
    ("Cost changes the best trade", 1, [1, 5, 3, 8], 2, 3),
    ("Single day with a cost", 1, [5], 2, 0),
]
 
passed = 0
total = 0
 
 
def check(version, name, result, expected):
    global passed, total
    total += 1
    if result == expected:
        passed += 1
        print(f"PASS  {version}: {name} (got {result})")
    else:
        print(f"FAIL  {version}: {name} (expected {expected}, got {result})")
 
 
print("Original problem")
for name, k, prices, expected in edge_cases:
    check("Baseline", name, baseline.Solution().maxProfit(k, prices), expected)
    check("DP      ", name, DPBaseline.Solution().maxProfit(k, prices), expected)
 
print("\nHolding-cost twist")
for name, k, prices, cost, expected in twist_edge_cases:
    check("Baseline twist", name, baseline_twist.Solution().maxProfit(k, prices, cost), expected)
    check("DP twist      ", name, DPcostTwist.Solution().maxProfit(k, prices, cost), expected)
 
print(f"\n{passed} out of {total} tests passed")

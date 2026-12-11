
"""
Problem: Best Time to Buy and Sell Stock
LeetCode: 121
Difficulty: Easy
Topic: Arrays, Greedy

Approach:
- Track the minimum stock price encountered so far.
- Calculate the profit if we sell at the current price.
- Keep updating the maximum profit.

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution(object):
    def maxProfit(self, prices):
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit

"""
Problem: Richest Customer Wealth
LeetCode: https://leetcode.com/problems/richest-customer-wealth/
Difficulty: Easy
Topic: Arrays / 2D Arrays

Approach:
Calculate the total wealth of each customer using sum().
Store each total and return the maximum.

Time Complexity: O(m * n)
Space Complexity: O(m)
"""

class Solution(object):
    def maximumWealth(self, accounts):

        wealth = []

        for customer in accounts:
            wealth.append(sum(customer))

        return max(wealth)   

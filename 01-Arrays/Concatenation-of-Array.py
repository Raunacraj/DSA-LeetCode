
"""
Problem: Concatenation of Array
LeetCode: https://leetcode.com/problems/concatenation-of-array/
Difficulty: Easy
Topic: Arrays

Approach:
Concatenate the list with itself using the + operator.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution(object):
    def getConcatenation(self, nums):
        return nums + nums


"""
Problem: Contains Duplicate
LeetCode: https://leetcode.com/problems/contains-duplicate/
Difficulty: Easy
Topic: Arrays / Hashing

Approach:
Convert the list into a set.
Sets store only unique elements.
If the lengths differ, duplicates exist.

Time Complexity: O(n) average
Space Complexity: O(n)
"""

class Solution(object):
    def containsDuplicate(self, nums):
        unique_numbers = set(nums)
        
        if len(nums) != len(unique_numbers):
            return True
        else:
            return False

anotheer smaller version :-

class Solution(object):
    def containsDuplicate(self, nums):
        unique_numbers = set(nums)
        return len(nums) != len(unique_numbers)

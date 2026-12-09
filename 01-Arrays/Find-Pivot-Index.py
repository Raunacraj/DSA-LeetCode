
"""
Problem: Find Pivot Index
LeetCode: https://leetcode.com/problems/find-pivot-index/
Difficulty: Easy
Topic: Arrays / Prefix Sum

Approach:
Calculate the total sum first.
Maintain a running left sum.
Calculate right sum using:
total_sum - left_sum - current_element.

Time Complexity: O(n)
Space Complexity: O(1)
"""

def pivotIndex(nums):
    total_sum = sum(nums)
    left_sum = 0

    for i in range(len(nums)):
        current = nums[i]
        right_sum = total_sum - left_sum - current

        if left_sum == right_sum:
            return i

        left_sum += current

    return -1

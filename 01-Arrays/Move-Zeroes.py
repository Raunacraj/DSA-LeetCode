
"""
Problem: Move Zeroes
LeetCode: 283
Difficulty: Easy
Topic: Arrays, Two Pointers

Approach:
- Use two pointers, i and j.
- i traverses the entire array.
- j tracks the position for the next non-zero element.
- Swap non-zero elements into their correct positions.
- Zeroes automatically move towards the end.

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution(object):
    def moveZeroes(self, nums):
        j = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1

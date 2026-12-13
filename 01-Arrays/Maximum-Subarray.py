
"""
Problem: Maximum Subarray
LeetCode: 53
Difficulty: Medium
Topic: Arrays, Kadane's Algorithm

Approach:
- Initialize current_sum and max_sum with the first element.
- Traverse the remaining array.
- At each element, decide whether to:
  1. Start a new subarray.
  2. Extend the existing subarray.
- Update the maximum sum whenever a larger sum is found.

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution(object):
    def maxSubArray(self, nums):
        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)

        return max_sum

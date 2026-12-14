from typing import List


class Solution:

  def productExceptSelf(self, nums: List[int]) -> List[int]:
    n = len(nums)

    list1 = [1] * n
    for i in range(1, n):
      list1[i] = list1[i - 1] * nums[i - 1]

    list2 = [1] * n
    for i in range(n - 2, -1, -1):
      list2[i] = list2[i + 1] * nums[i + 1]

    ans = [0] * n
    for i in range(n):
      ans[i] = list1[i] * list2[i]

    return ans

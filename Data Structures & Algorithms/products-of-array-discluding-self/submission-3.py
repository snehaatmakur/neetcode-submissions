import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [1] * n

        # 1. Left-to-right pass: store product of all elements before index i
        prefix = 1
        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]

        # 2. Right-to-left pass: multiply by product of all elements after index i
        suffix = 1
        for i in range(n - 1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]

        return ans
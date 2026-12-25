class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        cur_max = 1
        cur_min = 1

        for n in nums:
            temp_max = cur_max * n
            
            cur_max = max(temp_max, n * cur_min, n)
            cur_min = min(temp_max, n * cur_min, n)
            
            res = max(res, cur_max)
            
        return res

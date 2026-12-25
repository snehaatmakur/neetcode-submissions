class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False
        
        subset_limit = sum(nums) // 2

        memo = {}

        def dfs(i, remaining):
            if remaining == 0:
                return True
            if i >= len(nums) or remaining < 0:
                return False
            if (i, remaining) in memo:
                return memo[(i, remaining)]

            use = dfs(i + 1, remaining - nums[i])
            dont_use = dfs(i + 1, remaining)
            
            memo[(i, remaining)] = use or dont_use
            return use or dont_use

        return dfs(0, subset_limit)
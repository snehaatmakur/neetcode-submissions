class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}

        def dfs(i: int, prev_i: int) -> int:
            if i == len(nums):
                return 0
            if (i, prev_i) in memo:
                return memo[(i, prev_i)]

            # Choice 1: Skip nums[i]
            best = dfs(i + 1, prev_i)

            # Choice 2: Include nums[i]
            if prev_i == -1 or nums[i] > nums[prev_i]:
                best = max(best, 1 + dfs(i + 1, i))

            memo[(i, prev_i)] = best
            return best

        return dfs(0, -1)
            

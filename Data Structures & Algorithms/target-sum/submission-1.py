class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}

        def dfs(i, count):
            if i == len(nums):
                return 1 if count == target else 0
            
            state = (i, count)
            if state in memo:
                return memo[state]
            
            #addition 
            addition = dfs(i + 1, count + nums[i])
            #subtraction
            subtraction = dfs(i + 1, count - nums[i])

            memo[state] = addition + subtraction
            return memo[state]
        
        return dfs(0, 0)



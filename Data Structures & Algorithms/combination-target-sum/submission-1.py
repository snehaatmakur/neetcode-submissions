class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def dfs(i, path, remaining):
            # Base case 1: we hit the target! Save a COPY of the path
            if remaining == 0:
                result.append(path.copy())
                return

            # Base case 2: we went over the target or ran out of numbers
            if remaining < 0 or i >= len(nums):
                return

            path.append(nums[i])
            dfs(i, path, remaining - nums[i])
            
            path.pop()
            dfs(i + 1, path, remaining)

        dfs(0, [], target)
        return result
        
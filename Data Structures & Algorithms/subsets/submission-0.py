class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def backtrack(index):
            # Base case: reached the end of the array
            if index == len(nums):
                result.append(subset.copy())
                return

            # Choice 1: Include nums[index]
            subset.append(nums[index])
            backtrack(index + 1)

            # Choice 2: Exclude nums[index] (backtrack)
            subset.pop()
            backtrack(index + 1)

        backtrack(0)
        return result
        
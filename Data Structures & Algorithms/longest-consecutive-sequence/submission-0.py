class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        best = 1
        streak = 1

        for i in range(len(nums) - 1):
            if nums[i + 1] == nums[i]:
                continue
            if nums[i + 1] == nums[i] + 1:
                streak += 1
                best = max(best, streak)
            else:
                streak = 1

        return best

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_vals = set()

        for val in nums:
            if val in num_vals:
                return True
            else:
                num_vals.add(val)
        return False
        
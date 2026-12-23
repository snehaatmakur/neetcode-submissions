from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        def rob_linear(houses: List[int]) -> int:
            @cache
            def money(i: int) -> int:
                if i >= len(houses):
                    return 0
                return houses[i] + max(money(i + 2), money(i + 3))

            return max(money(0), money(1))

        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
        
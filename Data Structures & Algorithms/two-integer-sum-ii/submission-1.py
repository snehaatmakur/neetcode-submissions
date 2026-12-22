class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(0, len(numbers)):
            num = numbers[i]
            if (target - num) in seen:
                return sorted([i + 1, seen[target - num] + 1])
            else:
                seen[num] = i
        return []


        
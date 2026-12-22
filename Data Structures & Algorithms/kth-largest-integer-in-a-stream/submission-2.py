class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        nums.sort()
        self.k = k
        if k > len(nums):
            self.place = 0
        else:
            self.place = self.nums[-k]

    def add(self, val: int) -> int:
        self.nums.append(val)
        self.nums.sort()
        self.place = self.nums[-(self.k)]
        return self.place

        

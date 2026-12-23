class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)

    def findMedian(self) -> float:
        nums_len = len(self.nums)
        self.nums.sort()

        if nums_len % 2 == 1:
            return self.nums[nums_len // 2]
        else:
            return (self.nums[nums_len // 2] + self.nums[(nums_len // 2) - 1]) / 2
        
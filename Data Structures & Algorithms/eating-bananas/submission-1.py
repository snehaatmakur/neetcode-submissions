class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #piles.sort()

        low = 1
        high = max(piles)
        
        while low < high:
            mid = (low + high) // 2
            total_hours = sum(math.ceil(p / mid) for p in piles)

            if total_hours <= h:
                high = mid
            else:
                low = mid + 1

        return low






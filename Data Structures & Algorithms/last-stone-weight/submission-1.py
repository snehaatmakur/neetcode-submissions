class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-s for s in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            first = heapq.heappop(maxHeap)
            second = heapq.heappop(maxHeap)

            if first != second:
                heapq.heappush(maxHeap, first - second)  # -8 - (-7) = -1

        return -maxHeap[0] if maxHeap else 0

        
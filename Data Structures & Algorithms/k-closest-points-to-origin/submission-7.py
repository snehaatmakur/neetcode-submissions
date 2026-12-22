class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        func = lambda x,y: abs(math.sqrt((x - 0)**2 + (y - 0)**2))

        dists = []
        for i in range(len(points)):
            x, y = points[i]
            dists.append([func(x, y), i])
            
        heap = []
        for dist, i in dists:
            heapq.heappush(heap, (dist, i))

        result = []
        for _ in range(k):
            dist, i = heapq.heappop(heap)
            result.append(points[i])

        return result
        
        

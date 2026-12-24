class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return []
        
        intervals.sort(key=lambda x: x[0])

        overlap = 0
        
        prev_end = intervals[0][1]
        
        for current in intervals[1:]:
            if current[0] < prev_end:
                # Overlap found
                overlap += 1
                prev_end = min(prev_end, current[1])
            else:
                # No overlap
                prev_end = current[1]
                
        return overlap

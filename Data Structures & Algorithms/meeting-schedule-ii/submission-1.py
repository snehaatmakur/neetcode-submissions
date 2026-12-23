"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals.sort(key=lambda x: x.start)
        
        # Min-heap to track the earliest end time across all rooms
        curr_end = []

        for interval in intervals:
            # If the earliest-ending room is free by the time this meeting starts
            if curr_end and interval.start >= curr_end[0]:
                # Free up that room (remove its old end time)
                heapq.heappop(curr_end)
            
            # Assign the meeting to a room (either the freed one or a brand new one)
            heapq.heappush(curr_end, interval.end)

        return len(curr_end)
        
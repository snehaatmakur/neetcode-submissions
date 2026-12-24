class CountSquares:

    def __init__(self):
        self.points_count = defaultdict(int)
        

    def add(self, point: List[int]) -> None:
        self.points_count[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        x1, y1 = point
        total_squares = 0
        
        # Iterate over all unique points to find valid diagonal corners (x3, y3)
        for (x3, y3), count3 in self.points_count.items():
            # Check for positive area and equal side lengths
            if abs(x1 - x3) != abs(y1 - y3) or x1 == x3:
                continue
            
            # The other two corners must be (x1, y3) and (x3, y1)
            count2 = self.points_count.get((x1, y3), 0)
            count4 = self.points_count.get((x3, y1), 0)
            
            total_squares += count3 * count2 * count4
            
        return total_squares        

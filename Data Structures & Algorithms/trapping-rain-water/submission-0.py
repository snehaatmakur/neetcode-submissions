class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        total_water = 0
        first_h = 0

        while first_h < n and height[first_h] == 0:
            first_h += 1

        while first_h < n - 1:
            next_h = first_h + 1
            tallest_after = next_h

            while next_h < n and height[next_h] < height[first_h]:
                if height[next_h] >= height[tallest_after]:
                    tallest_after = next_h
                next_h += 1

            if next_h < n:
                right_wall = next_h
            else:
                right_wall = tallest_after

            water_level = min(height[first_h], height[right_wall])
            for curr in range(first_h + 1, right_wall):
                total_water += water_level - height[curr]

            first_h = right_wall

        return total_water


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        num_tasks = len(tasks)

        counts = {}
        for task in tasks:
            if task in counts:
                counts[task] += 1
            else:
                counts[task] = 1
        
        max_count = max(counts.values())

        num_max = 0
        for count in counts.values():
            if count == max_count:
                num_max += 1

        min_cycles = (max_count - 1) * (n + 1) + num_max

        return max(num_tasks, min_cycles)
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        moves = [
            (1, 0),
            (0, 1),
        ]
        ROWS, COLS = len(grid), len(grid[0])

        # dijkstra? 
        h = []
        visited = set()
        heapq.heappush(h, (grid[0][0], 0, 0)) # cost, r, c
        while h:
            cost, r, c = heapq.heappop(h)
            # print(r, c)
            if r == ROWS-1 and c == COLS-1:
                return cost
            if (r,c) in visited:
                continue
            visited.add((r,c))
            
            for dr, dc in moves:
                new_r, new_c = dr + r, dc + c
                if 0 <= new_r < ROWS and 0 <= new_c < COLS and (new_r, new_c) not in visited:
                    heapq.heappush(h, (cost + grid[new_r][new_c], new_r, new_c))

        return 0
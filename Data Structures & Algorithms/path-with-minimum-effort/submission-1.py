class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        # heights[row][col] -> move top left to bottom right
        # can move up/down/left/right
        moves = [
            (-1, 0), 
            (+1, 0),
            (0, +1), 
            (0, -1),
        ]
        # minimize effort from all directions
        # graph of weighted edges, dijkstra should provide this
        # using a heap during BFS, choose always the cheapest cost. 
        # but the cost here isn't just the edge, it's max(prevCost, nodeHeight - targetNodeHeight)
        h = []
        heapq.heappush(h, (0,0,0))
        visited = set()
        target = (len(heights)-1, len(heights[0])-1)
        while h:
            prevCost, r, c = heapq.heappop(h)
            if (r,c) == target:
                return prevCost
            if (r,c) in visited:
                continue
            
            visited.add((r, c)) 
            prevHeight = heights[r][c]
            for dr, dc in moves:
                new_r, new_c = dr + r, dc + c
                if (
                    0 <= new_r < len(heights) and 
                    0 <= new_c < len(heights[0]) and 
                    (new_r, new_c) not in visited
                ):
                    newHeight = heights[new_r][new_c]
                    cost = max(abs(newHeight-prevHeight), prevCost)
                    heapq.heappush(h, (cost, new_r, new_c))
                    

            

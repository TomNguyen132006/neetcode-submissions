class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        heap = [(grid[0][0], 0 ,0)]
        water = 0
        seen = {(0,0)}
        while heap:
            height, r , c = heapq.heappop(heap)
            water = max(water, height)
            if r == c == len(grid) -1:
                return water
            for nr, nc in (r+1, c), (r-1, c), (r, c+1), (r, c-1):
                if 0 <= nr < len(grid)  and 0 <= nc < len(grid) and (nr,nc) not in seen:
                    seen.add((nr,nc))
                    heapq.heappush(heap, (grid[nr][nc], nr, nc)) 


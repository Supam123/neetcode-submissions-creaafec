class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows,cols = len(grid),len(grid[0])
        visited = set()
        def dfs(r,c):
            if r<0 or c<0 or r==rows or c==cols or grid[r][c] == 0 or (r,c) in visited:
                return 0
            
            visited.add((r,c))
            area = 0
            area += 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1)+dfs(r,c-1)

            return area
        
        maxarea = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    area = dfs(r,c)
                    maxarea =  max(area, maxarea)
        return maxarea
        
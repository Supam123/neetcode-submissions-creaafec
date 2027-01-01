class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        rows,cols = len(grid),len(grid[0])
        q = deque()
        visit = set()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh +=1
                elif grid[r][c] == 2:
                    q.append((r,c))
                    visit.add((r,c))
        directions = [[-1,0],[1,0],[0,1],[0,-1]]
        time  = 0
        while q and fresh>0:
            for _ in range(len(q)):
                r,c = q.popleft()
                for dr,dc in directions:
                    nr,nc = r+dr,c+dc
                    if nr<0 or nc<0 or nr == rows or nc ==cols or (nr,nc) in visit or grid[nr][nc]==0:
                        continue
                    q.append((nr,nc))
                    visit.add((nr,nc))
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1












                    
        
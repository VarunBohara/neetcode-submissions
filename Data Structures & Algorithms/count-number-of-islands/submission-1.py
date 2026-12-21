class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        H = len(grid)
        W = len(grid[0])
        total = 0
        
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        
        def traverse(sr, sc):
            queue = deque([(sr, sc)])
            grid[sr][sc] = "0"
            
            while queue:
                r, c = queue.popleft()
                
                for dr, dc in dirs:
                    rr = r + dr
                    cc = c + dc
                    
                    if rr < 0 or rr >= H or cc < 0 or cc >= W:
                        continue
                    if grid[rr][cc] != "1":
                        continue
                    
                    grid[rr][cc] = "0"
                    queue.append((rr, cc))

        for i in range(H):
            for j in range(W):
                if grid[i][j] == "1":
                    total += 1
                    traverse(i, j)

        return total